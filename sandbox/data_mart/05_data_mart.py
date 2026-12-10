from os import environ

import pandas as pd
from IPython.display import display
from sqlalchemy import Numeric, create_engine

"""
L'intérêt fondamental du Data Mart est de préparer les données pour répondre 
à un besoin métier précis, ici l'analyse des performances commerciales par produit, 
sans devoir recalculer les indicateurs à chaque consultation d'un tableau de bord.
"""


# 1. Connexion à PostgreSQL
# DATABASE_URL contient les informations de connexion à la base.
engine = create_engine(environ["DATABASE_URL"])


# 2. Extraction des données du Data Warehouse
# read_sql() exécute la requête SQL et retourne un DataFrame pandas.
# Chaque ligne du DataFrame correspond à une vente.
sales = pd.read_sql(
    """
    SELECT sale_id, product, quantity, net_amount
    FROM atelier_ventes.fact_sales
    """,
    engine,
)


# 3. Construction du Data Mart
# groupby() regroupe les ventes par produit.
# as_index=False conserve product comme une colonne classique.
#
# agg() applique plusieurs fonctions d'agrégation à chaque groupe.
# Syntaxe : nouvelle_colonne=("colonne_source", "fonction")

mart = sales.groupby("product", as_index=False).agg(

    # Chiffre d'affaires : somme des montants nets.
    revenue=("net_amount", "sum"),

    # Nombre de ventes : nombre de lignes dans chaque groupe.
    sales_count=("sale_id", "size"),

    # Nombre total d'unités vendues : somme des quantités.
    units=("quantity", "sum"),
)


# 4. Calcul du montant moyen par vente
# On divise le chiffre d'affaires par le nombre de ventes.
# round(2) arrondit le résultat à deux décimales.
mart["average_sale"] = (
    mart["revenue"] / mart["sales_count"]
).round(2)


# 5. Chargement du Data Mart dans PostgreSQL
# Le DataFrame mart contient désormais une seule ligne par produit.
mart.to_sql(
    "mart_products",           # Nom de la table à créer.
    engine,                    # Connexion à PostgreSQL.
    schema="atelier_ventes",    # Schéma de destination.
    if_exists="replace",       # Supprime et recrée la table si elle existe.
    index=False,               # Ne stocke pas l'index du DataFrame.

    # Définition des types SQL pour les montants monétaires.
    # Numeric(12, 2) : 12 chiffres au total, dont 2 décimales.
    dtype={
        "revenue": Numeric(12, 2),
        "average_sale": Numeric(12, 2),
    },
)


# 6. Affichage du Data Mart
# sort_values() trie les produits selon leur chiffre d'affaires.
# ascending=False applique un tri décroissant.
display(mart.sort_values("revenue", ascending=False))