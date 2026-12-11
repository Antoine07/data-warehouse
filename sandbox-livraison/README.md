# TP · Piloter les livraisons de colis à Genève

**TP de synthèse · 6 h**

Construisez un **entrepôt en étoile** à partir des données d’un transporteur qui dessert Genève et les communes voisines. Livrez un **notebook reproductible** qui lance les tests et le pipeline, explique vos choix de traitement et appuie une décision par équipe sur les indicateurs des data marts.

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

---

## Démarrer et comprendre les sources

Le bilan est établi au **10 décembre 2026 à 12 h, heure de Genève**. Utilisez `OBSERVED_AT` comme instant de référence et `BATCH_ID` comme identifiant du lot. Vous pourrez ainsi rejouer les mêmes fichiers et comparer les résultats.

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

| Source | Contenu | Colonnes utiles |
| --- | --- | --- |
| `data/deliveries.csv` | Registre des colis prévus. Environ 80 000 lignes. | `delivery_id`, `customer_id`, `zone_id`, `route_id`, `shipped_at`, `promised_at`, `cost_chf`, `distance_km`. Le coût et la distance sont imputés au colis. |
| `data/tracking_events.csv` | Événements de suivi des colis (scans). Environ 240 000 lignes. | `event_id`, `delivery_id`, `event_at`, `status`. |
| API `GET /zones` | Référentiel des zones de livraison. | `zone_id`, `municipality`. |
| API `GET /routes` | Référentiel des tournées réutilisées d’un jour à l’autre. | `route_id`, `depot`, `vehicle`. |

Un **scan** enregistre une étape du suivi d’un colis à une heure donnée. Par exemple, le transporteur peut lire son code-barres au moment de la prise en charge. Le fichier `data/tracking_events.csv` contient cette ligne.

```csv
event_id,delivery_id,event_at,status
E0209968,L069453,2026-10-24T13:48:00+02:00,PICKED_UP
```

Le scan `E0209968` indique que le colis `L069453` a été pris en charge (`PICKED_UP`) le 24 octobre 2026 à 13 h 48.

`extract_api.py` enregistre `zones.json` et `routes.json` dans `data/extraits`. Le script de départ `pipeline.py` ouvre les quatre entrées dans DuckDB, affiche quelques lignes des CSV et vérifie l’accès à PostgreSQL. Vous y ajouterez les traitements. Le test fourni vérifie que les valeurs sont lues en texte brut.

---

## Exercice 1 — Explorer les fichiers et les référentiels

Récupérez les deux référentiels avec l’API ou les fichiers fournis. Explorez les quatre sources dans DuckDB. Qu’est-ce que chacune permet de connaître sur une livraison ? Quelles données pourraient fausser le suivi ou les indicateurs métier ?

**À produire.** Un inventaire des sources avec leur grain, leurs volumes, les clés candidates et les rapprochements possibles. Illustrez les problèmes de qualité repérés dans chaque CSV avec des exemples tirés du lot.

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

Un **scan** est un événement de suivi horodaté, par exemple la prise en charge d’un colis ou sa remise au destinataire. Une ligne de `data/tracking_events.csv` décrit un événement. Le script de départ expose ce fichier dans la vue DuckDB `tracking_raw`. Le champ `delivery_id` indique le colis concerné, qui peut avoir plusieurs scans.

Partez de vos observations de l’exercice 1 pour définir ce qui rend une livraison ou un scan exploitable par les équipes. Décidez quelles données conserver, corriger ou écarter. Justifiez vos règles avec des exemples et mettez-les en œuvre dans le pipeline.

**À produire.** `valid_deliveries` contient une ligne par livraison retenue et `valid_tracking_events` une ligne par scan retenu, rattaché à une livraison valide. Dans `rejected_deliveries` et `rejected_tracking_events`, conservez les valeurs brutes, le lot et le motif du rejet.

**Contrôle.** Produisez `batch_report` pour expliquer, sur chacun des deux CSV, l’écart entre le volume reçu et le volume conservé. Les totaux doivent rendre compte de toutes les lignes reçues.

---

## Exercice 3 — Reconstruire le suivi et le tester

Reconstituez l’état de chaque livraison à `OBSERVED_AT`. Expliquez comment vous rendez cet état reproductible, y compris lorsque deux scans indiquent la même heure ou qu’une livraison n’a aucun scan. Une livraison effectuée exactement à l’heure promise est ponctuelle.

**À produire.** `prepared_deliveries` contient une ligne par livraison valide, son statut et l’heure du dernier scan, si elle existe. Pour un colis livré, renseignez l’heure de livraison, la ponctualité et le retard en minutes.

**Tests.** Choisissez des cas représentatifs et des cas limites pour vos règles de nettoyage et de suivi. Écrivez des tests Pytest avec de petits jeux de données qui passent par les traitements du pipeline. Vérifiez également que chaque livraison valide apparaît une seule fois dans `prepared_deliveries`.

---

## Exercice 4 — Charger l’entrepôt en étoile

Le fait décrit **une livraison de colis**. Le schéma ci-dessous propose quatre dimensions. Vous pouvez l’adapter en conservant au moins trois axes d’analyse utiles aux équipes. Indiquez le grain, les clés, les mesures et la provenance des champs de votre modèle.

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

**À produire.** Chargez les faits, les dimensions, les rejets et `batch_report` dans le schéma PostgreSQL `dw_geneva`. Choisissez les types et les contraintes adaptés aux données. Les agrégations par jour ou par mois utilisent la date promise à Genève.

**Contrôle.** Le lot doit être chargé dans son ensemble, avec retour à l’état précédent en cas d’échec. Après deux chargements du même lot, vérifiez l’intégrité des liens entre les faits et les dimensions, la stabilité des volumes et celle du total des coûts.

---

## Exercice 5 — Produire trois data marts

Construisez les trois tables dans le schéma `mart_geneva` à partir de l’entrepôt. Justifiez les populations et les périodes utilisées pour vos indicateurs.

| Table | Grain | Résultat attendu |
| --- | --- | --- |
| `mart_punctuality` | Jour promis × zone × tournée | Des volumes, un taux de ponctualité et un retard moyen pour comparer les tournées. Précisez le dénominateur du taux. |
| `mart_costs` | Mois promis × zone | L’effectif, le coût total et le coût moyen des colis livrés, pour comparer les zones. |
| `mart_customer_follow_up` | Un colis en cours après l’heure promise | Le client, le colis, son dernier état connu et les informations qui permettent de prioriser le suivi. Justifiez votre ordre de priorité. |

**Analyse des coûts.** Choisissez un mois et analysez les colis livrés sur ce périmètre.

- **Pareto.** Montrez la concentration des coûts par zone et identifiez le plus petit ensemble de zones qui représente au moins 80 % du total.
- **Boîtes à moustaches.** Comparez les distributions du coût par colis entre plusieurs zones ou tournées. Expliquez ce que les distributions vous apprennent.
- **Dispersion.** Présentez par groupe l’effectif, la moyenne, l’écart-type échantillonnal et le coefficient de variation, qui rapporte l’écart-type à la moyenne.
- **Standardisation.** Calculez des z-scores sur les coûts par colis. Précisez le groupe de référence et interprétez quelques coûts inhabituels au sein de leur groupe. Expliquez comment vous signalez les indicateurs indéfinis.

**Contrôle.** Rapprochez les volumes et les coûts des data marts des faits qui entrent dans leurs calculs. Vérifiez l’unicité des colis dans la liste de suivi.

---

## Exercice 6 — Rejouer et présenter le lot dans un notebook

Créez `restitution.ipynb` dans le dossier du TP, au même niveau que `pipeline.py`. Une fois les référentiels dans `data/extraits`, utilisez le notebook pour rejouer le lot et présenter les résultats.

**Automatisation.** Lancez les tests depuis le notebook et conditionnez le chargement à leur réussite. Affichez `dw_geneva.batch_report` pour le lot traité, puis exploitez les data marts PostgreSQL avec pandas et SQLAlchemy.

**Restitution.** Présentez la ponctualité des tournées sous forme de graphique, les analyses de coûts de l’exercice 5 et un tableau des trois colis à traiter en priorité. Justifiez une décision par équipe à partir de ces résultats.

**À rendre.** Le notebook exécuté, le diagramme en étoile avec le grain et les clés, les scripts Python et SQL et les tests. Indiquez dans le notebook quels fichiers ont alimenté le lot.

**Vérification.** Redémarrez le noyau et lancez toutes les cellules dans l’ordre. Le même lot doit retrouver les mêmes volumes et montants dans PostgreSQL à chaque relance.

---

## Exercice facultatif — Créer un dashboard en React et TypeScript

Choisissez une décision à éclairer pour l’exploitation, la finance ou le service client. Créez un tableau de bord en **React et TypeScript** à partir des résultats de vos data marts. Un export JSON depuis le notebook suffit pour alimenter l’interface.

**À réaliser.** Affichez un indicateur clé, un graphique et un filtre adapté à la décision. Expliquez ce que l’équipe peut décider en lisant le tableau de bord.

**Avec l’IA.** Donnez-lui la question métier et la structure des données pour obtenir une première proposition de composants, puis adaptez le code. Vérifiez un indicateur affiché en le comparant au résultat du notebook sur le même périmètre.

**À joindre au notebook si vous réalisez le bonus.** Le code du dashboard et les commandes pour le lancer en local.
