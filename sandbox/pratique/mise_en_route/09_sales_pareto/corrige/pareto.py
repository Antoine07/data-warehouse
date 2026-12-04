"""Reproduire le nettoyage, les trois analyses et le graphique du mini-TP."""

from pathlib import Path

import duckdb
import matplotlib.pyplot as plt


CORRIGE = Path(__file__).resolve().parent
SEUIL = 0.8


def calculer_pareto(db, revenus_sql):
    return db.sql(f"""
        WITH revenue AS ({revenus_sql})
        SELECT item, ca,
               ca / NULLIF(SUM(ca) OVER (), 0) AS contribution,
               SUM(ca) OVER (
                   ORDER BY ca DESC, item
                   ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
               ) / NULLIF(SUM(ca) OVER (), 0) AS cumulative
        FROM revenue
        ORDER BY ca DESC, item
    """).df()


def tracer_pareto(produits):
    fig, ax = plt.subplots(figsize=(11, 5), layout="constrained")
    ax.bar(produits["product_id"], produits["ca"], color="#39725a", alpha=0.82)
    ax.set_xlabel("Produits")
    ax.set_ylabel("Chiffre d’affaires net (€)")
    ax.set_axisbelow(True)
    ax.grid(axis="y", alpha=0.2)

    ax2 = ax.twinx()
    ax2.plot(produits["product_id"], produits["cumulative"] * 100,
             marker="o", color="#a44d16", label="Contribution cumulée")
    ax2.axhline(SEUIL * 100, linestyle="--", color="#ac3030", label="Seuil de 80 %")
    ax2.set_ylabel("Contribution cumulée (%)")
    ax2.set_ylim(0, 105)
    ax2.legend(loc="lower right", bbox_to_anchor=(1, 0.12))
    ax.set_title("Analyse de Pareto du chiffre d’affaires")
    return fig


def main():
    plt.switch_backend("Agg")
    donnees = Path("/atelier/data")
    if not (donnees / "sales.csv").is_file():
        donnees = CORRIGE.parents[3] / "data"

    with duckdb.connect() as db:
        db.read_csv(str(donnees / "sales.csv"), all_varchar=True).create_view("sales_raw")
        db.read_csv(str(donnees / "products.csv")).create_view("products")
        db.execute((CORRIGE / "sales_clean.sql").read_text(encoding="utf-8"))
        db.execute("""
            CREATE TEMP VIEW amounts AS
            SELECT sale_id, product_id,
                   quantity * unit_price * (1 - COALESCE(discount, 0)) AS net_eur
            FROM sales_clean
        """)
        db.execute("""
            CREATE TEMP VIEW amounts_with_duplicate AS
            SELECT * FROM amounts
            UNION ALL
            SELECT * FROM amounts WHERE sale_id = 'V02'
        """)

        par_produit = """
            SELECT product_id AS item, SUM(net_eur) AS ca
            FROM {source}
            GROUP BY product_id
        """
        produits = calculer_pareto(db, par_produit.format(source="amounts"))
        doublon = calculer_pareto(db, par_produit.format(source="amounts_with_duplicate"))
        categories = calculer_pareto(db, """
            SELECT COALESCE(p.category, 'Hors catalogue') AS item, SUM(a.net_eur) AS ca
            FROM amounts AS a
            LEFT JOIN products AS p USING (product_id)
            GROUP BY 1
        """)

    produits = produits.rename(columns={"item": "product_id"})
    # Le produit qui fait franchir le seuil a encore un cumul précédent inférieur à 80 %.
    cumul = produits["cumulative"]
    prioritaires = produits.loc[cumul.notna() & cumul.shift(fill_value=0).lt(SEUIL), "product_id"]

    print(produits.to_string(index=False))
    print("\nProduits jusqu’au seuil de 80 %", ", ".join(prioritaires))
    print(f"Somme des contributions {produits['contribution'].sum(min_count=1):.10f}")
    print("\nAvec une occurrence supplémentaire de V02")
    print(doublon.head(4).to_string(index=False))
    print("\nAnalyse par catégorie")
    print(categories.rename(columns={"item": "category"}).to_string(index=False))

    fig = tracer_pareto(produits)
    fig.savefig(CORRIGE / "pareto.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    main()
