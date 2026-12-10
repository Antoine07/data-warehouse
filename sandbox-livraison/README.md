# TP · Piloter les livraisons de colis à Genève

**TP de synthèse · 6 h**

Un transporteur livre des colis à Genève et dans les communes voisines. Les livraisons prévues et les scans de suivi sont exportés séparément. Une API fournit les noms des zones et décrit les tournées.

| Équipe | Décision à éclairer |
| --- | --- |
| Exploitation | Quelles tournées faut-il examiner en priorité pour améliorer la ponctualité ? |
| Finance | Dans quelles zones le coût des livraisons se concentre-t-il ? |
| Service client | Quels clients faut-il prévenir car leur colis est toujours en cours après l’heure promise ? |

<figure class="course-diagram prep-flow" aria-label="Deux CSV et une API alimentent un ETL Python et DuckDB, puis un entrepôt PostgreSQL et trois data marts">
  <div class="prep-output"><strong>Sources brutes</strong><span>Livraisons · Scans · API de référentiels</span></div>
  <span aria-hidden="true">→</span>
  <div class="prep-output"><strong>ETL et tests</strong><span>Python · DuckDB · Pytest · Rejets documentés</span></div>
  <span aria-hidden="true">→</span>
  <div class="prep-output"><strong>PostgreSQL</strong><span>Entrepôt en étoile et trois data marts</span></div>
</figure>

Le bilan est établi au **10 décembre 2026 à 12 h, heure de Genève**. Utilisez `OBSERVED_AT` comme instant de référence et `BATCH_ID` comme identifiant du lot. Vous pourrez ainsi rejouer les mêmes fichiers et comparer les résultats.

---

## Démarrer et comprendre les sources

Le dossier `sandbox-livraison` contient le `compose.yaml` du TP, les sources dans `data` et le serveur Node.js dans `api`. Depuis la racine du dépôt, ouvrez ce dossier et lancez son JupyterLab, son PostgreSQL et l’API. L’encadré **Continuer avec les fichiers fournis**, dans l’exercice 1, permet de démarrer avec les deux référentiels JSON locaux.

```bash
cd sandbox-livraison
docker compose --profile api up -d --build --wait
```

Ouvrez JupyterLab à l’adresse `http://127.0.0.1:8886/lab`. L’atelier utilise les dépendances Python du cours, dont SQLAlchemy, psycopg, pandas, DuckDB, Matplotlib et Pytest. La base du TP est publiée sur le port local `5441` et `DATABASE_URL` la rend accessible depuis JupyterLab. Le dossier `sandbox-livraison` y est monté sous `/atelier`.

```bash
cd /atelier
python extract_api.py
python pipeline.py
python -m pytest -q
```

| Source | Grain | Colonnes utiles |
| --- | --- | --- |
| `data/deliveries.csv` | Une ligne par colis prévu, avant dédoublonnage. Environ 80 000 lignes. | `delivery_id`, `customer_id`, `zone_id`, `route_id`, `shipped_at`, `promised_at`, `cost_chf`, `distance_km`. Le coût et la distance sont imputés à ce colis. |
| `data/tracking_events.csv` | Un scan par ligne, avant dédoublonnage. Environ 240 000 lignes. | `event_id`, `delivery_id`, `event_at`, `status`. Un colis peut avoir plusieurs scans. |
| API `GET /zones` | Une zone de livraison. | `zone_id`, `municipality`. |
| API `GET /routes` | Un circuit réutilisé d’un jour à l’autre. | `route_id`, `depot`, `vehicle`. |

`extract_api.py` enregistre `zones.json` et `routes.json` dans `data/extraits`. Le script de départ `pipeline.py` ouvre les quatre entrées dans DuckDB, affiche quelques lignes des CSV et vérifie l’accès à PostgreSQL. Vous y ajouterez les traitements. Le test fourni vérifie que les valeurs sont lues en texte brut.

---

## Exercice 1 — Explorer les fichiers et les référentiels

Ajoutez vos requêtes dans `pipeline.py` à l’intérieur du bloc qui ouvre DuckDB. Relancez le script pour afficher les résultats.

1. **Récupérez les référentiels.** Interrogez l’API avec `extract_api.py` ou suivez l’encadré des fichiers fournis. Interrogez les vues `zones_raw` et `routes_raw` dans DuckDB. Repérez la colonne de chaque référentiel qui permet de rejoindre `deliveries_raw`.
2. **Profilez les deux CSV dans DuckDB.** Pour `deliveries_raw` et `tracking_raw`, comptez les lignes et les identifiants distincts (`delivery_id` pour les livraisons, `event_id` pour les scans). Repérez un identifiant répété dans chaque CSV et affichez toutes ses lignes pour distinguer copie exacte et versions différentes.
3. **Vérifiez les clés de jointure.** Contrôlez l’unicité des identifiants dans les référentiels. Cherchez les zones ou tournées inconnues dans `deliveries_raw`, puis les scans dont le `delivery_id` est absent de ce registre.

**À produire.** Un tableau des quatre entrées avec leur grain, leur clé, le nombre de lignes et le nombre de clés distinctes. Ajoutez un exemple d’anomalie pour chaque CSV.

<details><summary>Voir le script Python fourni pour interroger l’API</summary>

[Script Python](extract_api.py)

Vous pouvez aussi exécuter ce code dans une cellule JupyterLab. Le chemin `/atelier/data/extraits` désigne le dossier de sortie dans les deux cas. `urlopen` effectue une requête HTTP avec un délai maximal. Le script lit les deux réponses avant de les enregistrer. L’adresse `api-geneve` correspond au nom du service Docker accessible depuis JupyterLab.

Après une mise à jour du serveur de l’API, exécutez `docker compose --profile api restart api-geneve` depuis `sandbox-livraison`, puis relancez l’extraction.

</details>

<details><summary>Continuer avec les fichiers fournis</summary>

Les fichiers `data/zones.json` et `data/routes.json` contiennent les mêmes référentiels que l’API. Depuis la racine du dépôt, entrez dans `sandbox-livraison` et démarrez JupyterLab et PostgreSQL.

```bash
cd sandbox-livraison
docker compose up -d --build --wait
```

Ouvrez `http://127.0.0.1:8886/lab`, puis lancez ces commandes dans le terminal de JupyterLab.

```bash
cd /atelier
mkdir -p data/extraits
cp data/zones.json data/routes.json data/extraits/
python pipeline.py
python -m pytest -q
```

Les deux méthodes déposent `zones.json` et `routes.json` dans `data/extraits`. Procédez de même si vous mettez à jour une copie existante du TP, afin de charger les référentiels du lot fourni.

</details>

---

## Exercice 2 — Nettoyer et documenter les rejets

1. **Dédoublonnez.** Comptez et retirez les copies qui sont identiques sur toutes les colonnes brutes de chaque CSV. Ensuite, regroupez par `delivery_id` ou `event_id` après suppression des espaces. S’il reste plusieurs versions d’un même identifiant, rejetez-les toutes avant d’appliquer les autres règles.
2. **Validez les livraisons.** `delivery_id`, `customer_id`, `zone_id` et `route_id` doivent être renseignés après suppression des espaces. Les deux derniers doivent figurer dans leurs référentiels. `cost_chf` et `distance_km` doivent se convertir en nombres positifs ou nuls. `shipped_at` et `promised_at` doivent se convertir en horodatages. Vérifiez `shipped_at <= promised_at` et `shipped_at <= OBSERVED_AT`.
3. **Validez les scans.** `event_id` doit être renseigné et `delivery_id` doit exister dans `valid_deliveries`. Vérifiez que `event_at` est compris entre `shipped_at` et `OBSERVED_AT`, bornes incluses. Les statuts admis sont `PICKED_UP` (pris en charge), `OUT_FOR_DELIVERY` (en tournée), `DELIVERY_ATTEMPTED` (tentative), `DELIVERED` (livré) et `CANCELLED` (annulé).
4. **Rendez le tri vérifiable.** Créez `valid_deliveries`, `valid_tracking_events`, `rejected_deliveries` et `rejected_tracking_events`. Dans les rejets, conservez les valeurs brutes, `batch_id` et `reason`. Si une ligne échoue à plusieurs contrôles, retenez le premier motif selon un ordre que vous expliquez.

**Contrôle.** Préparez `batch_report` avec une ligne par fichier CSV et par lot. Gardez `source`, `batch_id`, `observed_at`, `raw_rows`, `exact_duplicates`, `valid_rows` et `rejected_rows`. Vérifiez l’égalité `raw_rows = exact_duplicates + valid_rows + rejected_rows`. Comptez aussi les rejets par `reason`.

<details><summary>Indice sur les valeurs et les jointures</summary>

`TRIM` et `NULLIF` aident à repérer les champs vides. `TRY_CAST` permet de séparer les valeurs numériques ou temporelles illisibles. Gardez les colonnes d’origine pour expliquer une conversion qui échoue. Une jointure externe avec le référentiel permet de retrouver les codes inconnus.

</details>

---

## Exercice 3 — Reconstruire le suivi et le tester

1. **Choisissez le dernier scan valide.** Pour un même `delivery_id`, classez par `event_at` décroissant. En cas d’égalité, utilisez `event_id` décroissant. Gardez un seul scan, puis rejoignez `valid_deliveries` par une jointure externe qui conserve toutes les livraisons valides.
2. **Calculez l’état à l’instant du bilan.** Dans `prepared_deliveries`, renseignez `status` et `last_event_at` à partir du scan retenu. Sans scan valide, utilisez `NO_TRACKING` et laissez `last_event_at` à `NULL`. Pour `DELIVERED`, renseignez `delivered_at`, calculez `on_time` avec `delivered_at <= promised_at` et `delay_minutes` comme le dépassement en minutes, avec un minimum de zéro. Pour les autres statuts, ces trois colonnes sont à `NULL`.
3. **Ajoutez des tests Pytest en mémoire.** À partir de petits jeux de données, appelez les mêmes fonctions ou requêtes que le pipeline. Dans `test_pipeline.py`, préparez au moins un test pour chacun des quatre cas suivants.

| Cas à tester | Comportement attendu |
| --- | --- |
| Un coût illisible ou une zone inconnue | La livraison est rejetée avec le bon motif. |
| Une copie exacte et un identifiant avec deux versions | La copie compte une fois, les versions contradictoires sont écartées. |
| Deux scans pris au même instant pour un colis et aucun scan pour un autre | Le plus grand `event_id` départage les scans. Le colis sans scan reste présent avec `NO_TRACKING`. |
| Un scan antérieur à l’expédition et un colis livré exactement à l’heure promise | Le scan incohérent est rejeté et la livraison à l’heure est ponctuelle. |

**Contrôle.** `prepared_deliveries` doit avoir autant de lignes que `valid_deliveries`. Dans le résultat, `COUNT(*)` et `COUNT(DISTINCT delivery_id)` doivent être égaux.

<details><summary>Indice sur le dernier scan</summary>

`ROW_NUMBER()` donne un rang à chaque scan dans une partition par `delivery_id`. Identifiez le rang qui correspond au dernier scan après avoir défini l’ordre. Comparez les nombres de lignes avant et après la jointure.

</details>

---

## Exercice 4 — Charger l’entrepôt en étoile

Le grain de `fact_deliveries` est **une ligne par livraison de colis**. Complétez cette étoile avec les clés primaires et étrangères, les mesures et la provenance des champs de chaque table.

<figure class="course-diagram prep-flow geneve-star" aria-label="fact_deliveries au centre, reliée à dim_date, dim_zone, dim_route et dim_customer">
  <div class="prep-output geneve-fait"><strong>fact_deliveries</strong><span>Une livraison de colis</span></div>
  <div class="prep-output geneve-date"><strong>dim_date</strong><span>Jour promis à Genève</span></div>
  <div class="prep-output geneve-zone"><strong>dim_zone</strong><span>Commune</span></div>
  <div class="prep-output geneve-tournee"><strong>dim_route</strong><span>Dépôt et véhicule</span></div>
  <div class="prep-output geneve-client"><strong>dim_customer</strong><span>Compte client</span></div>
  <span class="geneve-lien-date" aria-hidden="true">↓</span>
  <span class="geneve-lien-zone" aria-hidden="true">→</span>
  <span class="geneve-lien-tournee" aria-hidden="true">←</span>
  <span class="geneve-lien-client" aria-hidden="true">↑</span>
</figure>

1. **Créez le schéma `dw_geneva` dans PostgreSQL.** Alimentez `dim_zone` et `dim_route` avec les référentiels et `dim_customer` avec les identifiants des clients des livraisons valides. Une ligne de `dim_date` représente un jour promis à Genève. Calculez `promised_date` dans le fuseau `Europe/Zurich` et reliez-le à `dim_date.calendar_date`. Utilisez `TIMESTAMPTZ` pour les horodatages et `NUMERIC(12, 2)` pour `cost_chf`.
2. **Chargez les dimensions puis les faits.** La clé du fait est `delivery_id`. Reliez chaque ligne à sa date, sa zone, sa tournée et son client. Reprenez les horodatages, le statut et les mesures de `prepared_deliveries`, ainsi que `batch_id`. Chargez aussi `rejected_deliveries`, `rejected_tracking_events` et `batch_report` dans `dw_geneva`.
3. **Rendez le chargement relançable.** Rejouez le même instantané dans une seule transaction. Si vous videz les tables du TP, commencez par les faits, puis les dimensions. Rechargez ensuite les dimensions avant les faits. Utilisez `connect_postgres()` pour ouvrir la connexion.

**Contrôle.** Relancez le chargement deux fois. Vérifiez le nombre de faits, l’absence de clés orphelines et le total des coûts. Ils doivent être identiques après les deux chargements, pour le même lot.

<details><summary>Indice sur la transaction</summary>

Avec SQLAlchemy, `with engine.begin() as connection` valide les opérations ensemble si le bloc réussit. En cas d’erreur, la transaction est annulée. Avec `to_sql`, ajoutez les lignes aux tables existantes avec `if_exists="append"` afin de conserver les contraintes définies en SQL.

Dans PostgreSQL, `(promised_at AT TIME ZONE 'Europe/Zurich')::date` donne la date de la promesse à Genève à partir d’une colonne `TIMESTAMPTZ`.

</details>

---

## Exercice 5 — Produire trois data marts

Créez ces tables dans le schéma `mart_geneva` à partir de `dw_geneva`. Chaque table doit répondre à la question d’une équipe.

| Table | Grain | Colonnes et règles attendues |
| --- | --- | --- |
| `mart_punctuality` | Jour promis × zone × tournée | Calculez `delivery_count`, `delivered_count` et `on_time_count`. Le taux `on_time_rate` divise les ponctuels par les livrés et vaut `NULL` si le nombre de livrés est nul. `average_delay_minutes` est la moyenne des retards parmi les colis livrés en retard. |
| `mart_costs` | Mois promis × zone | Pour les colis `DELIVERED`, calculez `delivered_count`, `total_cost_chf`, `average_cost_chf` et l’écart-type échantillonnal `cost_stddev_chf`. `month_start` est le premier jour du mois promis. Le coefficient de variation `cost_cv` vaut `NULL` avec moins de deux colis ou un coût moyen nul. |
| `mart_customer_follow_up` | Un colis en cours après l’heure promise | Retenez `PICKED_UP`, `OUT_FOR_DELIVERY` et `DELIVERY_ATTEMPTED` lorsque `promised_at < observed_at`. Affichez le client, le colis, la zone, la tournée, le dernier scan et l’heure promise. `overdue_minutes` est la différence `observed_at - promised_at` en minutes. Triez par dépassement décroissant puis par `delivery_id` en cas d’égalité. |

1. **Exploitation.** Choisissez une tournée à examiner sur une période que vous précisez. Justifiez votre choix avec le volume livré et le taux de ponctualité. Pour agréger plusieurs jours, additionnez les volumes avant de recalculer le taux.
2. **Finance.** Choisissez un mois. Classez les zones par coût total décroissant, calculez leur part cumulée et tracez le Pareto. Identifiez les zones nécessaires pour atteindre au moins 80 % du coût.
3. **Service client.** Relevez les trois colis à traiter en priorité à l’instant du bilan. Indiquez quel indicateur détermine cet ordre.

**Contrôles.** La somme de `delivery_count` doit retrouver le nombre de faits. La somme de `total_cost_chf` doit retrouver le coût des seuls colis livrés. Vérifiez enfin l’unicité de `delivery_id` et les deux critères de suivi dans la liste client.

---

## Exercice 6 — Rejouer et présenter le lot dans un notebook

Créez `restitution.ipynb` dans le dossier du TP, au même niveau que `pipeline.py`. Une fois les référentiels dans `data/extraits`, utilisez le notebook pour rejouer le lot et présenter les résultats.

1. **Lancez les tests puis le pipeline.** Exécutez les deux commandes dans la même cellule. Affichez le résultat des tests et arrêtez la cellule dès qu’une commande échoue.
2. **Lisez les résultats dans PostgreSQL.** Affichez `dw_geneva.batch_report` pour le lot traité. Lisez les trois data marts de `mart_geneva` avec pandas et SQLAlchemy.
3. **Présentez les décisions.** Tracez le taux de ponctualité par tournée en pourcentage et le Pareto des coûts pour une période précisée. Affichez les trois colis prioritaires dans un tableau. Justifiez une décision par équipe à partir de ces résultats.

<details><summary>Exemple pour lancer les tests puis le pipeline</summary>

```python
import subprocess
import sys

for step in (["-m", "pytest", "-q"], ["pipeline.py"]):
    result = subprocess.run(
        [sys.executable, *step], text=True,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
    )
    print(result.stdout)
    result.check_returncode()
```

</details>

**À rendre.** Le notebook exécuté, le diagramme en étoile avec le grain et les clés, les scripts Python et SQL et les tests. Indiquez dans le notebook quels fichiers ont alimenté le lot.

**Vérification.** Redémarrez le noyau et lancez toutes les cellules dans l’ordre. Le même lot doit retrouver les mêmes volumes et montants dans PostgreSQL à chaque relance.
