# Data Warehouse · Transport et logistique

Support de formation Satom IT & Learning Solutions. Le fil rouge suit les livraisons d’un transporteur autour de Genève.

## Consulter le cours

Ouvrez [le cours](docs/index.html) dans un navigateur. Les supports alternent deux cartes de théorie et un exercice. Les cartes de QCM donnent un retour après chaque réponse validée.

## Utiliser la sandbox

- [`data/`](sandbox/data/) contient les jeux de données partagés. `pipeline_sales.csv` et `pipeline_products.csv` servent aux premiers exercices SQL. `sales.csv` et `products.csv` forment le lot étendu de DuckDB et de Pareto.
- [`exercices/`](sandbox/exercices/README.md) contient un dossier par exercice, avec l’énoncé et les fichiers à compléter.
- [`corrections/`](sandbox/corrections/README.md) rassemble un corrigé de référence par exercice.

Depuis la racine du dépôt, lancez Docker Compose.

```sh
docker compose -f docker/compose.yaml up --build --wait
docker compose -f docker/compose.yaml port atelier 8888
```

Ouvrez l’adresse indiquée avec le préfixe `http://` et le chemin `/lab`. Les trois dossiers apparaissent dans JupyterLab sous `/atelier`.

```sh
docker compose -f docker/compose.yaml exec postgres psql -U student -d formation
docker compose -f docker/compose.yaml exec atelier python corrections/03_preparer_donnees/06_audit/prepare_deliveries.py
docker compose -f docker/compose.yaml down
```

PostgreSQL écoute sur `postgres:5432` dans le conteneur. Depuis l’ordinateur, retrouvez le port publié avec `docker compose -f docker/compose.yaml port postgres 5432`. La base de démonstration est `formation`, avec le compte `student` et le mot de passe `student`. Les variables `JUPYTER_HOST_PORT` et `POSTGRES_HOST_PORT` permettent de changer les ports.

La préparation du lot de départ retrouve **15 lignes lues, 7 préparées et 8 rejetées**. Ajoutez `--charger` pour écrire le lot dans PostgreSQL. Pour tester le jeu étendu, ajoutez `--csv data/deliveries_250.csv`.

## Lancer le fil rouge

Dans le terminal JupyterLab, placez-vous dans `/atelier/exercices/parcours` et commencez par `python run.py 01`. Pour l’option Prefect, démarrez l’atelier avec la configuration complémentaire.

```sh
docker compose -f docker/compose.yaml -f docker/compose.prefect.yaml up --build --wait
```

## Modifier les supports

Modifiez les fichiers de `docs/supports/` pour la théorie et les QCM. Le générateur insère les énoncés depuis `sandbox/exercices/` et les corrigés de référence depuis `sandbox/corrections/`.

```sh
npm ci
npm run build
```
