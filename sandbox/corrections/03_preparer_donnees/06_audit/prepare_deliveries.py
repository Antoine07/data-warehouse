import argparse
import os
from decimal import Decimal
from pathlib import Path

import pandas as pd
from sqlalchemy import Date, Numeric, create_engine


def parse_utc_timestamps(values):
    """Parse ISO timestamps that include an explicit UTC offset."""
    text = values.str.strip()
    has_offset = text.str.fullmatch(
        r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:\d{2})"
    )
    return pd.to_datetime(text.where(has_offset), format="ISO8601", utc=True, errors="coerce")


def prepare_deliveries(raw_deliveries, trips, *, drivers, vehicles, zones):
    rows = raw_deliveries.copy()
    rows.insert(0, "ligne_source", range(2, len(rows) + 2))
    for column in ("livraison_id", "tournee_id", "chauffeur_id", "vehicule_id", "zone_id", "statut"):
        rows[column] = rows[column].str.strip().str.upper()

    # Revenir à la valeur brute pour distinguer une heure vide d’une heure illisible.
    has_delivery_time = rows["livree_a"].str.strip().ne("").to_numpy()
    for column in ("promise_a", "livree_a", "exporte_a"):
        rows[column] = parse_utc_timestamps(rows[column])

    amounts = rows["cout_chf"].str.strip().str.replace(",", ".", regex=False)
    valid_chf_format = amounts.str.fullmatch(r"[0-9]{1,7}(?:\.[0-9]{1,2})?")
    rows["cout_chf"] = amounts.where(valid_chf_format).map(Decimal, na_action="ignore")
    rows = rows.merge(trips, how="left", on="livraison_id", validate="many_to_one")
    rows["distance_m"] = rows["distance_m"].astype("Int64")

    reasons = pd.Series(pd.NA, index=rows.index, dtype="string")

    def reject(mask, reason):
        reasons.loc[reasons.isna() & mask] = reason

    reject(rows["livraison_id"].eq(""), "identifiant_manquant")
    reject(rows["exporte_a"].isna(), "export_sans_horodatage_valide")

    # Garder le dernier export unique et expliquer chaque version écartée.
    valid_exports = rows["exporte_a"].where(reasons.isna())
    latest_export = valid_exports.groupby(rows["livraison_id"]).transform("max")
    reject(valid_exports.lt(latest_export), "version_ancienne")
    latest_versions = rows.loc[reasons.isna(), "livraison_id"]
    ambiguous_indices = latest_versions.index[latest_versions.duplicated(keep=False)]
    reject(rows.index.isin(ambiguous_indices), "version_ambigue")

    delivered = rows["statut"].eq("LIVREE")
    reject(rows["tournee_id"].eq(""), "tournee_manquante")
    reject(~rows["statut"].isin(["LIVREE", "ANNULEE"]), "statut_inconnu")
    reject(rows["promise_a"].isna(), "promesse_sans_horodatage_valide")
    reject(delivered & rows["livree_a"].isna(), "livraison_sans_horodatage_valide")
    reject(~delivered & has_delivery_time, "annulation_avec_heure_livree")
    reject(rows["cout_chf"].isna(), "cout_invalide")
    reject(~rows["chauffeur_id"].isin(drivers), "chauffeur_inconnu")
    reject(~rows["vehicule_id"].isin(vehicles), "vehicule_inconnu")
    reject(~rows["zone_id"].isin(zones), "zone_inconnue")
    reject(rows["distance_m"].lt(0).fillna(False), "distance_negative")

    prepared = rows.loc[reasons.isna()].copy()
    difference_minutes = (prepared["livree_a"] - prepared["promise_a"]).dt.total_seconds() / 60
    prepared["retard_minutes"] = difference_minutes.clip(lower=0).round(2)
    prepared["ponctuelle"] = difference_minutes.le(0).astype("boolean").where(difference_minutes.notna())
    prepared["jour_promis_local"] = prepared["promise_a"].dt.tz_convert("Europe/Zurich").dt.date
    prepared["jour_livre_local"] = prepared["livree_a"].dt.tz_convert("Europe/Zurich").dt.date

    rejections = rows.loc[reasons.notna(), ["ligne_source", "livraison_id"]].assign(motif=reasons)
    return prepared, rejections


def load_staging(engine, prepared, rejections):
    sql_types = {
        "cout_chf": Numeric(9, 2),
        "retard_minutes": Numeric(12, 2),
        "jour_promis_local": Date(),
        "jour_livre_local": Date(),
    }
    # Replace both tables in one transaction so they refer to the same batch.
    with engine.begin() as connection:
        connection.exec_driver_sql("TRUNCATE staging.livraisons_preparees, staging.rejets_livraisons")
        prepared.to_sql(
            "livraisons_preparees", connection, schema="staging",
            if_exists="append", index=False, dtype=sql_types,
        )
        rejections.to_sql("rejets_livraisons", connection, schema="staging", if_exists="append", index=False)


def main():
    parser = argparse.ArgumentParser(description="Préparer le lot de livraisons de l’atelier.")
    parser.add_argument("--csv", type=Path, default=Path(__file__).resolve().parents[3] / "data" / "deliveries.csv")
    parser.add_argument("--load", "--charger", dest="load", action="store_true", help="Remplacer le lot dans le schéma staging.")
    options = parser.parse_args()

    raw_deliveries = pd.read_csv(options.csv, dtype="string", keep_default_na=False)
    engine = create_engine(os.environ["DATABASE_URL"])
    try:
        with engine.connect() as connection:
            trips = pd.read_sql("SELECT livraison_id, distance_m FROM sources.trajets", connection)
            drivers = pd.read_sql("SELECT chauffeur_id FROM sources.chauffeurs", connection)["chauffeur_id"]
            vehicles = pd.read_sql("SELECT vehicule_id FROM sources.vehicules", connection)["vehicule_id"]
            zones = pd.read_sql("SELECT zone_id FROM sources.zones", connection)["zone_id"]

        prepared, rejections = prepare_deliveries(
            raw_deliveries, trips, drivers=drivers, vehicles=vehicles, zones=zones
        )
        print(f"{len(raw_deliveries)} lignes lues, {len(prepared)} préparées, {len(rejections)} rejetées.")
        if not rejections.empty:
            print(rejections.to_string(index=False))

        if options.load:
            load_staging(engine, prepared, rejections)
    finally:
        engine.dispose()


if __name__ == "__main__":
    main()
