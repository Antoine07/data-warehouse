import numpy as np


def positive_temperatures(temperatures):
    """Renvoie les températures strictement positives."""
    return temperatures[temperatures > 0]


def clean_temperatures(temperatures):
    """Remplace les températures invalides par la moyenne des valeurs valides."""
    # Repérer les températures renseignées dans l’intervalle autorisé.
    valid = ~np.isnan(temperatures) & (temperatures >= -20) & (temperatures <= 25)
    if not valid.any():
        raise ValueError("Aucune température valide pour calculer la moyenne.")

    # Garder les valeurs valides et remplacer les autres par leur moyenne.
    mean = temperatures[valid].mean()
    return np.where(valid, temperatures, mean)


def convert_quantity(db, quantity):
    """Convertit une quantité textuelle en entier avec DuckDB."""
    # Le paramètre ? reçoit quantity. fetchone()[0] lit la valeur obtenue.
    return db.execute("SELECT TRY_CAST(? AS INTEGER)", [quantity]).fetchone()[0]


def fill_missing_discount(db, discount):
    """Renvoie la remise renseignée ou zéro quand elle est absente."""
    # DuckDB interprète None comme NULL dans la requête.
    return db.execute("SELECT COALESCE(TRY_CAST(? AS DOUBLE), 0)", [discount]).fetchone()[0]


def distinct_sale_ids(db):
    
    return db.execute("""
        SELECT DISTINCT sale_id
        FROM sales
        ORDER BY sale_id
    """).fetchall()


def positive_quantities(db):
    """Renvoie les lignes dont la quantité est strictement positive."""
    # La condition > 0 écarte aussi le zéro.
    return db.execute("""
        SELECT quantity
        FROM sales
        WHERE quantity > 0
    """).fetchall()


def summarize_clean_sales(db):
    """Renvoie le nombre de ventes retenues et leur montant total."""
    return  db.execute("""
       WITH sales_typed AS(
           SELECT 
            TRY_CAST(quantity as INTEGER) AS quantity,
            TRY_CAST(price as DOUBLE) AS price
        FROM sales_raw
       )
       SELECT COUNT(*), SUM(quantity*price)
       FROM sales_typed
       WHERE quantity > 0
    """).fetchone()
