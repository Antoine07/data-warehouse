# Distinguer coût invalide et coût nul

Dans `query.sql`, convertissez les valeurs de `cout_chf` du CSV en `DECIMAL(9,2)`. Les deux séparateurs décimaux du fichier sont acceptés. Une chaîne illisible donne `NULL`. Sur les 15 lignes brutes, renvoyez trois compteurs dans cet ordre : montants lisibles, montants illisibles, montants exactement égaux à zéro.

**Contrôle.** Les deux premiers compteurs doivent totaliser 15. Repérez la valeur illisible et expliquez ce qu’on perdrait en la remplaçant par zéro.

Depuis `/atelier/exercices/exercices_duckdb`, lancez `python run_query.py 06_costs/query.sql`.
