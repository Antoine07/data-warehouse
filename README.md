# Data Warehouse · Transport et logistique

Support de formation Satom IT & Learning Solutions. Le TP de synthèse suit les livraisons de colis d’un transporteur autour de Genève.

## Consulter le cours

Ouvrez [le cours](docs/index.html) dans un navigateur. Les supports alternent deux cartes de théorie et un exercice. Les cartes de QCM donnent un retour après chaque réponse validée.

## Utiliser la sandbox

- [`data/`](sandbox/data/) contient les jeux de données partagés. `pipeline_sales.csv` et `pipeline_products.csv` servent aux premiers exercices SQL. `sales.csv` et `products.csv` forment le lot étendu de DuckDB et de Pareto.
- [`exercices/`](sandbox/exercices/README.md) contient un dossier par exercice, avec l’énoncé et les fichiers à compléter.

Depuis la racine du dépôt, lancez Docker Compose.

```sh
docker compose -f docker/compose.yaml up --build --wait
docker compose -f docker/compose.yaml port atelier 8888
```

Ouvrez l’adresse indiquée avec le préfixe `http://` et le chemin `/lab`. Vous retrouvez les données et les exercices dans JupyterLab sous `/atelier`.

```sh
docker compose -f docker/compose.yaml exec postgres psql -U student -d formation
docker compose -f docker/compose.yaml down
```

PostgreSQL écoute sur `postgres:5432` dans le conteneur. Depuis l’ordinateur, retrouvez le port publié avec `docker compose -f docker/compose.yaml port postgres 5432`. La base de démonstration est `formation`, avec le compte `student` et le mot de passe `student`. Les variables `JUPYTER_HOST_PORT` et `POSTGRES_HOST_PORT` permettent de changer les ports.

## Lancer le TP de synthèse

Le [sujet du TP](docs/tp_geneve.html) guide la construction de l’entrepôt et de trois data marts. Le dossier [sandbox-livraison](sandbox-livraison/README.md) possède son propre Compose. Depuis la racine du dépôt, entrez dans ce dossier pour démarrer JupyterLab et PostgreSQL.

```sh
cd sandbox-livraison
docker compose up -d --build --wait
```

Ouvrez JupyterLab à `http://127.0.0.1:8886/lab`. Le PostgreSQL du TP utilise le port local `5441`. Les variables `LIVRAISON_JUPYTER_PORT` et `LIVRAISON_POSTGRES_PORT` permettent de changer ces ports. Pour démarrer également l’API, utilisez cette commande depuis `sandbox-livraison`.

```sh
docker compose --profile api up -d --build --wait
```

Dans le terminal de JupyterLab, lancez les fichiers de départ une fois l’API démarrée.

```sh
cd /atelier
python extraire_api.py
python pipeline.py
python -m pytest -q
```

`extraire_api.py` sauvegarde les réponses de l’API dans `data/extraits`. Pour continuer avec les référentiels JSON fournis, suivez l’encadré de l’[exercice 1](docs/tp_geneve.html#slide-3).

Pour l’atelier d’orchestration, utilisez la [configuration Prefect](docker/compose.prefect.yaml).

## Modifier les supports

Modifiez les fichiers de `docs/supports/` pour la théorie et les QCM. Le générateur insère les énoncés depuis `sandbox/exercices/` et `sandbox-livraison/`.

```sh
npm ci
npm run build
```
