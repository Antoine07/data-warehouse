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

Le [sujet du TP](docs/tp_geneve.html) guide la construction de l’entrepôt et de trois data marts. Démarrez l’API du TP avec la sandbox depuis la racine du dépôt.

```sh
docker compose -f docker/compose.yaml -f docker/compose.tp.yaml up -d --build --wait
docker compose -f docker/compose.yaml port atelier 8888
```

Dans le terminal de JupyterLab, lancez les fichiers de départ.

```sh
cd /atelier/exercices/tp_geneve
python extraire_api.py
python pipeline.py
python -m pytest -q
```

Les deux CSV et les référentiels sont dans `sandbox/data/tp_geneve`. `extraire_api.py` sauvegarde les réponses de l’API dans le sous-dossier `extraits`.

Pour l’atelier d’orchestration, utilisez la [configuration Prefect](docker/compose.prefect.yaml).

## Modifier les supports

Modifiez les fichiers de `docs/supports/` pour la théorie et les QCM. Le générateur insère les énoncés depuis `sandbox/exercices/`.

```sh
npm ci
npm run build
```
