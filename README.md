# Data Warehouse · Transport et logistique

Support de formation Satom IT & Learning Solutions. Le cas fil rouge suit l’activité d’un transporteur autour de Genève à partir de données de livraison et de trajet préparées pour l’atelier.

## Consulter le cours

Ouvrir [docs/index.html](docs/index.html) dans un navigateur. La [mise en route](docs/index.html#exercices) propose deux ETL, cinq exercices SQL et un TP pytest. Dans JupyterLab, ouvrez `mise_en_route/`. Chaque exercice a son dossier numéroté. Les requêtes SQL utilisent les deux CSV du huitième exercice. Le cours sur le transport commence ensuite par [le besoin métier](docs/01_besoin_metier.html), se poursuit avec [la modélisation dimensionnelle](docs/02_modeliser.html), puis aborde [le nettoyage et la préparation des données](docs/03_preparer_donnees.html).

Les supports HTML s’ouvrent hors ligne. Ils reprennent les styles et la navigation du dépôt [maths-data](https://github.com/Antoine07/maths-data/tree/e7eb42f/docs). Sur GitHub Pages, le dossier `docs/` se publie directement.

## Démarrer le bac à sable

Depuis la racine du dépôt, avec Docker et son extension Compose :

```sh
docker compose -f sandbox/compose.yaml up --build --wait
docker compose -f sandbox/compose.yaml port atelier 8888
```

La seconde commande affiche l’adresse locale et le port de JupyterLab. Ouvrir cette adresse avec le préfixe `http://` et le chemin `/lab` pour accéder directement aux notebooks. Les exercices Python se lancent depuis le conteneur `atelier` ou depuis un notebook dans JupyterLab.

```sh
docker compose -f sandbox/compose.yaml exec postgres psql -U student -d formation
docker compose -f sandbox/compose.yaml exec atelier python prepare_deliveries.py
docker compose -f sandbox/compose.yaml down
```

Depuis `atelier`, PostgreSQL écoute à `postgres:5432`. Depuis un client sur l’ordinateur, utiliser l’adresse indiquée par `docker compose -f sandbox/compose.yaml port postgres 5432`. Le compte de démonstration est `student` / `student`, sur la base `formation`. Les ports sont accessibles depuis l’ordinateur qui lance Docker. `POSTGRES_HOST_PORT` et `JUPYTER_HOST_PORT` permettent d’en changer si besoin.

Le script affiche **15 lignes lues, 7 lignes préparées et 8 rejets** sur le lot fourni. L’option `--charger` remplace le lot dans les deux tables de `staging` au sein d’une transaction. Les entrées du TP se trouvent dans `sandbox/data/` et le schéma `sources` de PostgreSQL. Le volume PostgreSQL est conservé après `docker compose down`.

### Outils pour les TP

L’image de départ inclut DuckDB pour interroger les données en SQL, Matplotlib pour tracer le diagramme de Pareto, PyArrow pour lire et écrire du Parquet, Pandera pour valider les tables pandas et pytest pour tester les calculs.

Pour le TP d’orchestration, enregistrez les notebooks ouverts, puis lancez la variante avec Prefect depuis la racine du dépôt.

```sh
docker compose -f sandbox/compose.yaml -f sandbox/compose.prefect.yaml up --build --wait
docker compose -f sandbox/compose.yaml exec atelier prefect version
```

La commande reconstruit l’atelier avec Prefect et conserve les données PostgreSQL. Pour revenir au socle, relancez la commande de démarrage standard.

### Noms des fichiers du code

Les scripts et les fichiers de données portent des noms anglais. Les anciens chemins cités dans les supports renvoient aux mêmes fichiers. Pour l’exercice de répartition, ouvrez `etl_exercises/01_cost_allocation/delivery_costs.ipynb` dans JupyterLab. Le notebook et le test appellent `allocate_cost` sur un DataFrame pandas. La dernière cellule charge le DataFrame obtenu dans DuckDB. Pour le deuxième exercice, ouvrez `etl_exercises/02_reference_costs/reference_costs.ipynb` et complétez le SQL dans ce même dossier. Les en-têtes des CSV restent ceux des sources étudiées en cours.

### Travailler sur 250 livraisons

Le fichier synthétique `sandbox/data/deliveries_250.csv` reprend les lignes du petit lot et ajoute des livraisons sur plusieurs journées. Il contient **250 identifiants distincts** après normalisation et **252 lignes** avec les versions de L002 et L011. Dans JupyterLab, ouvrez `data/deliveries_250.csv`. Pour vérifier ce lot avec le script de préparation, lancez depuis la racine du dépôt :

```sh
docker compose -f sandbox/compose.yaml exec atelier python prepare_deliveries.py --csv data/deliveries_250.csv
```

## Modifier les supports

Les fichiers sous `docs/supports/` font référence. Chaque séparateur Markdown `---`, après l’en-tête Marp, commence une carte. Les supports enchaînent deux cartes de théorie et une carte d’exercice. À la fin, chaque question de QCM occupe sa propre carte.

L’[index des corrigés](sandbox/pratique/exercices_cours/README.md) relie chaque énoncé à son corrigé de référence. La carte d’exercice lit le `README.md` lié par « Énoncé de l’exercice » et affiche le corrigé sous un volet replié. Le mini-TP Pareto réunit ses réponses, son script et son graphique dans `corrige/`.

Avec Node.js 18 ou supérieur, les deux commandes suivantes régénèrent les présentations.

```sh
npm ci
npm run build
```

Le fichier `docs/index.html` regroupe les chapitres et les instructions de l’atelier.
