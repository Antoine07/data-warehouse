# Du registre de Genève au bilan du matin

Depuis la racine du terminal JupyterLab, tapez `cd exercices/parcours` puis `python run.py 01`. Avancez de 01 à 12 en changeant le numéro. Dans un notebook ouvert dans `exercices/parcours`, utilisez `%run run.py 01`. Fermez toute autre connexion au fichier avant de passer au terminal.

Chaque dossier contient un énoncé et un fichier à compléter. Les étapes partagent `transport.duckdb`. Le lanceur crée quatre schémas vides. En 04, il expose le CSV sous le nom `source_file` et copie en lecture seule depuis PostgreSQL les référentiels dans `raw`. Les écritures ont lieu dans DuckDB. Gardez un dernier `SELECT` dans chaque script SQL pour afficher un contrôle.

Les étapes 01 à 03 travaillent sur un extrait du registre. La chaîne quotidienne commence en 04 avec le fichier complet. Pour reprendre une étape, relancez-la puis rejouez celles qui en dépendent. Utilisez `CREATE OR REPLACE TABLE` pour ce lot unique. Cette méthode écrase le résultat précédent et ne conserve pas plusieurs journées d’export.

Le support « Du registre au bilan » détaille les calculs et les règles. À rendre en fin de parcours, les scripts, les tests et une recommandation chiffrée à l’exploitation.
