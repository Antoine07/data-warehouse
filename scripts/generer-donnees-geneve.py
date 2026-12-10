"""Génère les sources déterministes du TP Genève dans sandbox-livraison/data."""

import csv
import json
from datetime import datetime, timedelta
from pathlib import Path
from random import Random
from zoneinfo import ZoneInfo


DATA_DIR = Path(__file__).resolve().parents[1] / "sandbox-livraison" / "data"
FUSEAU = ZoneInfo("Europe/Zurich")
DEBUT = datetime(2026, 9, 1, 6, tzinfo=FUSEAU)
OBSERVE_LE = datetime(2026, 12, 10, 12, tzinfo=FUSEAU)
NB_LIVRAISONS = 80_000


def ecrire_csv(nom: str, lignes: list[dict[str, str]]) -> None:
    with (DATA_DIR / nom).open("w", encoding="utf-8", newline="") as fichier:
        contenu = csv.DictWriter(fichier, fieldnames=list(lignes[0]), lineterminator="\n")
        contenu.writeheader()
        contenu.writerows(lignes)


def generer() -> None:
    alea = Random(20261210)
    communes = (
        "Genève", "Carouge", "Lancy", "Meyrin", "Vernier", "Onex", "Thônex",
        "Le Grand-Saconnex", "Chêne-Bourg", "Bernex", "Plan-les-Ouates", "Versoix",
    )
    zones = [{"zone_id": f"Z{i:02d}", "commune": commune} for i, commune in enumerate(communes, 1)]
    tournees = [
        {"tournee_id": f"T{i:02d}", "depot": depot, "vehicule": vehicule}
        for i, (depot, vehicule) in enumerate(
            ((depot, vehicule) for depot in ("Carouge", "Satigny")
             for vehicule in ("Fourgon", "Fourgon électrique", "Vélo cargo") for _ in range(4)),
            1,
        )
    ]
    sans_suivi = set(alea.sample(range(NB_LIVRAISONS), 60))
    livraisons = []
    evenements = []

    for i in range(NB_LIVRAISONS):
        livraison_id = f"L{i + 1:06d}"
        zone = alea.choices(range(len(zones)), weights=[20, 12, 11, 10, 10, 8, 6, 6, 5, 5, 4, 3])[0]
        tournee = 2 * zone + alea.randrange(2)
        if i < 1_600:
            expedie = OBSERVE_LE - timedelta(minutes=alea.randint(5, 15 * 60))
        else:
            jour = DEBUT + timedelta(days=alea.randrange((OBSERVE_LE - DEBUT).days))
            expedie = jour + timedelta(minutes=alea.randrange(9 * 60))

        promis = expedie + timedelta(hours=alea.choice((4, 6, 8, 24)))
        distance = alea.randint(40, 350 + 135 * (zone + 1))
        cout = 350 + distance * 2 + alea.randint(0, 390)
        livraisons.append({
            "livraison_id": livraison_id,
            "client_id": f"C{alea.randint(1, 1_200):04d}",
            "zone_id": zones[zone]["zone_id"],
            "tournee_id": tournees[tournee]["tournee_id"],
            "expedie_le": expedie.isoformat(timespec="seconds"),
            "promis_le": promis.isoformat(timespec="seconds"),
            "cout_chf": f"{cout / 100:.2f}",
            "distance_km": f"{distance / 100:.2f}",
        })

        if i in sans_suivi:
            continue

        etapes = [
            (expedie, "PRIS_EN_CHARGE"),
            (expedie + timedelta(minutes=alea.randint(35, 95)), "EN_TOURNEE"),
        ]
        if alea.random() < 0.035:
            etapes.append((expedie + timedelta(hours=2), "ANNULE"))
        else:
            retard = alea.randint(-110, 0)
            if alea.random() < 0.09 + 0.018 * zone + 0.02 * (tournee % 2):
                retard = alea.randint(10, 210)
                if alea.random() < 0.25:
                    etapes.append((promis, "TENTATIVE"))
            etapes.append((promis + timedelta(minutes=retard), "LIVRE"))

        for date, statut in etapes:
            if date <= OBSERVE_LE:
                evenements.append({
                    "evenement_id": f"E{len(evenements) + 1:07d}",
                    "livraison_id": livraison_id,
                    "horodatage": date.isoformat(timespec="seconds"),
                    "statut": statut,
                })

    # Les défauts occupent des lignes distinctes. Les copies et les versions
    # contradictoires sont ajoutées après génération des données normales.
    defauts_livraisons = (
        ("cout_chf", "illisible"), ("cout_chf", ""), ("distance_km", "-2.50"),
        ("promis_le", "date inconnue"), ("zone_id", "Z99"), ("tournee_id", "T99"),
        ("client_id", " "), ("promis_le", "2026-08-31T12:00:00+02:00"),
    )
    choix = alea.sample(range(NB_LIVRAISONS), 480)
    for j, (colonne, valeur) in enumerate(defauts_livraisons):
        for i in choix[j * 35:(j + 1) * 35]:
            livraisons[i][colonne] = valeur
    livraisons.extend(livraisons[i].copy() for i in choix[280:440])
    for i in choix[440:]:
        cout_modifie = float(livraisons[i]["cout_chf"]) + 5
        livraisons.append({**livraisons[i], "cout_chf": f"{cout_modifie:.2f}"})

    defauts_evenements = (
        ("livraison_id", "L999999"), ("horodatage", "illisible"),
        ("horodatage", "2026-08-31T12:00:00+02:00"), ("statut", "INCONNU"),
    )
    choix = alea.sample(range(len(evenements)), 320)
    for j, (colonne, valeur) in enumerate(defauts_evenements):
        for i in choix[j * 30:(j + 1) * 30]:
            evenements[i][colonne] = valeur
    evenements.extend(evenements[i].copy() for i in choix[120:280])
    for i in choix[280:]:
        autre_statut = "LIVRE" if evenements[i]["statut"] == "ANNULE" else "ANNULE"
        evenements.append({**evenements[i], "statut": autre_statut})

    alea.shuffle(livraisons)
    alea.shuffle(evenements)
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    ecrire_csv("livraisons.csv", livraisons)
    ecrire_csv("suivi_colis.csv", evenements)
    for nom, donnees in (("zones", zones), ("tournees", tournees)):
        (DATA_DIR / f"{nom}.json").write_text(json.dumps(donnees, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{len(livraisons):,} lignes de livraison et {len(evenements):,} événements")


if __name__ == "__main__":
    generer()
