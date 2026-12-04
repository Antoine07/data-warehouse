# 12 exercices de SQL, DuckDB et pytest

Dans JupyterLab, placez-vous dans `/atelier/exercices/exercices_duckdb`. Chaque requête s’exécute dans une nouvelle base en mémoire.

```sh
python run_query.py 01_counts/query.sql
python -m pytest -q test_sql.py -k test_01
```

Pour les requêtes 01 à 09, modifiez le fichier `query.sql` de chaque exercice. Pour les exercices 10 à 12, utilisez les fixtures `db` et `query` dans le fichier de test fourni.

| Table | Données disponibles |
| --- | --- |
| `registre` | L’extrait pédagogique ci-dessous. Les heures concernent un seul jour, en heure locale. `cout` est en CHF. |
| `brut` | Le vrai `data/deliveries.csv`, lu en texte pour conserver les valeurs d’origine. Une même livraison peut apparaître dans plusieurs exports. |
| `traces` | Un échantillon GPS volontairement incomplet pour les exercices 8 et 9. Seules L001 (3 200 m) et L002 (4 700 m) ont une mesure. |

| id | tournee | statut | promise | reelle | cout |
| --- | --- | --- | --- | --- | ---: |
| L001 | T-A | LIVREE | 09:00 | 08:55 | 12,40 |
| L002 | T-A | LIVREE | 09:30 | 09:40 | 15,10 |
| L003 | T-B | LIVREE | 10:00 | 10:00 | 9,50 |
| L004 | T-B | ANNULEE | 11:00 | NULL | 0,00 |

## Exercices

1. [Compter les lignes et les valeurs connues](01_counts/README.md)
2. [Définir la ponctualité au niveau d’une livraison](02_punctuality/README.md)
3. [Comparer les coûts et les effectifs par tournée](03_routes/README.md)
4. [Reconstituer le taux global](04_overall_rate/README.md)
5. [Retrouver les doublons masqués par le format des codes](05_duplicates/README.md)
6. [Distinguer coût invalide et coût nul](06_costs/README.md)
7. [Choisir la dernière version et signaler les égalités](07_versions/README.md)
8. [Joindre des traces sans perdre de livraison](08_gps_readings/README.md)
9. [Mesurer la couverture GPS avant de comparer les distances](09_coverage/README.md)
10. [Faire échouer le test sur une erreur de frontière](10_boundary_cases/README.md)
11. [Tester un dénominateur vide et des volumes inégaux](11_weighting/README.md)
12. [Rouvrir une base DuckDB et vérifier une relance](12_persistence/README.md)

## Corrigés

Les requêtes et les exemples de tests sont dans [le dossier de correction](../../corrections/exercices_duckdb/). Pour vérifier les neuf requêtes de référence, lancez `python -m pytest -q --corriges test_sql.py`.
