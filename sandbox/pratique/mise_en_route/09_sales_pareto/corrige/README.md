# Corrigé · Analyse de Pareto des ventes

Depuis un terminal dans ce dossier, lancer `python pareto.py`. Le script lit les CSV de l’atelier, crée `sales_clean` dans une connexion en mémoire, affiche les résultats et génère `pareto.png`. La requête `sales_clean.sql` s’exécute aussi dans le notebook après la création de la vue `sales_raw` et l’ouverture de `shop.duckdb`.

## Vérifier le nettoyage

Le CSV comporte 43 lignes. V02 est répétée à l’identique. V41 a une quantité négative et V42 a un taux de remise supérieur à 1. `sales_clean` contient 40 lignes et 40 identifiants distincts. Pour V05, `discount` vaut 0 et `discount_missing` vaut `TRUE`. V07 est une vente de 80 € pour le produit P99, absent du catalogue.

## Atteindre 80 % du chiffre d’affaires

Dans l’exemple à 60 € et 40 €, les contributions sont 0,60 et 0,40. Le cumul vaut 60 % après le premier produit et 100 % après le deuxième.

Sur le lot complet, les quatre premiers produits représentent **8 218,00 € sur 9 426,60 €**, soit **87,18 %**. Le quatrième produit fait franchir le seuil. Le cumul des trois premiers est de **77,21 %**.

| Rang | Produit | Chiffre d’affaires net |
| ---: | --- | ---: |
| 1 | P03 · Écran | 3 500,00 € |
| 2 | P01 · Clavier | 2 710,00 € |
| 3 | P04 · Casque | 1 068,00 € |
| 4 | P02 · Souris | 940,00 € |

## Mesurer l’effet du doublon V02

Une occurrence supplémentaire ajoute **150,00 €** au produit P02 et au total général. Son chiffre d’affaires passe de 940,00 € à 1 090,00 €, sa part de **9,97 % à 11,38 %**, et son rang de la quatrième à la troisième place. Le total devient **9 576,60 €**.

## Justifier que la somme des contributions vaut 1

Toutes les contributions ont le même dénominateur, le chiffre d’affaires total. En additionnant leurs numérateurs, on retrouve ce total. Tant qu’il est positif, le quotient vaut 1. La somme calculée en Python se vérifie avec une tolérance, car les parts renvoyées dans le DataFrame sont des nombres en virgule flottante.

## Refaire l’analyse par catégorie

Une jointure gauche sur `product_id` rattache les ventes au catalogue. Le groupe `Hors catalogue` rend visible la vente de P99 et permet de garder le même total général. Le catalogue contient un seul enregistrement par produit, ce qui évite de multiplier les ventes lors de la jointure.

| Catégorie | Chiffre d’affaires net |
| --- | ---: |
| Informatique | 7 374,50 € |
| Audio | 1 500,00 € |
| Accessoires | 254,60 € |
| Maison | 217,50 € |
| Hors catalogue | 80,00 € |

Le groupe Informatique seul représente **78,23 %** du total. Les deux premiers groupes représentent ensemble **94,14 %**.
