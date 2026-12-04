---
marp: true
html: true
---

# Du registre au bilan du matin

À 7 h, l’exploitation de Genève doit choisir une tournée à examiner. Le dispatch a corrigé une heure après le premier export. Une trace GPS manque. Le responsable vous demande quel chiffre il peut communiquer et comment le retrouver demain.

**Votre mission.** Partez de quatre livraisons, puis traitez le lot complet. Remettez un bilan par tournée, un registre des anomalies et un avis justifié en trois phrases.

**Démarrer dans JupyterLab.** Ouvrez un terminal à la racine de l’atelier. Tapez `cd exercices/parcours`. Dans chaque dossier, lisez `README.md` et complétez le fichier indiqué. Exécutez ensuite `python run.py 01` depuis `parcours`, en changeant le numéro. Dans un notebook ouvert à cet endroit, utilisez `%run run.py 01`.

<details><summary>Progression et livrables</summary>

Prérequis : savoir manipuler un DataFrame et lire une requête SQL. Le [support DuckDB](../duckdb.html) permet de revoir la connexion et les fichiers.

| Étape | Exercices | Production vérifiable |
|---|---|---|
| ETL avec pandas | 01–02 | Retards et pénalité simulée |
| DuckDB et SQL | 03 | Deux taux expliqués |
| ELT et qualité des sources | 04–07 | Copie brute et motif par anomalie |
| Modélisation et indicateurs | 08–10 | Étoile et deux bilans par tournée |
| Tests | 11 | Contrôles de cohérence et cas témoin |
| Orchestration | 12 | Relance stable, échec visible |

L’évaluation porte sur la justification des dénominateurs, la traçabilité d’une livraison et la capacité à reproduire le bilan.

</details>

---

## Mesurer le retard avec pandas

Retrouvez le [registre de départ](../01_besoin_metier.html#quelle-tourn%C3%A9e-examiner-en-premier). Les quatre lignes de l’exercice sont déjà sélectionnées. Ici les heures appartiennent au même jour. À 8 h 55, il s’est écoulé 8 × 60 + 55 = 535 minutes depuis minuit.

Pour une arrivée à 14 h 03 prévue à 14 h, l’écart signé vaut 843 − 840 = 3 min. Le retard `r = max(0, écart)` vaut 3 min. Pour une arrivée en avance, il vaut zéro. Une annulation n’a aucune durée mesurable.

Dans le fichier fourni, `build(db)` reçoit la connexion DuckDB. La commande `CREATE OR REPLACE TABLE … AS FROM deliveries` copie le DataFrame calculé dans une table persistante.

---

## Exercice 01 — Une avance peut-elle effacer un retard ?

[Énoncé de l’exercice](../../sandbox/exercices/parcours/01_delivery_delay/README.md)

---

## Calculer une pénalité par livraison

L’exploitation simule la règle `P(r) = 0,04 × r²` pour donner davantage de poids aux grands retards. Pour un retard de 3, le montant vaut `0,04 × 3² = 0,36 CHF`.

Le prototype calcule une pénalité par ligne de `staging.sample`. Si le retard est inconnu, la pénalité reste inconnue.

---

## Additionner des montants ligne par ligne

Avec une formule au carré, calculez le montant de chaque livraison avant de sommer la colonne. Comparer les retards totaux ne suffit pas pour retrouver leur pénalité.

En pandas, une expression sur la colonne `delay_min` s’applique à toutes les lignes. Le résultat rejoint les autres colonnes dans `staging.scored`.

---

## Exercice 02 — Un grand retard ou deux petits ?

[Énoncé de l’exercice](../../sandbox/exercices/parcours/02_delay_penalty/README.md)

---

## Passer des observations au taux global

Une agence honore 3 promesses sur 4. Une autre en honore 1 sur 1. Quelle question posez-vous ?

| Question | Calcul | Résultat |
|---|---|---|
| Quelle part des livraisons est ponctuelle ? | (3 + 1) ÷ (4 + 1) | 80 % |
| Quel est le taux moyen d’une agence, à poids égal ? | (75 % + 100 %) ÷ 2 | 87,5 % |

Pour chaque groupe, `ok` compte les ponctuelles et `n` les évaluables. Gardez les deux compteurs pour reconstruire `100 × Σok / Σn`. Le symbole Σ demande d’additionner les groupes. Si Σn vaut zéro, le taux reste inconnu.

---

## Compter les observations en SQL

En SQL, `NULLIF(n, 0)` renvoie `NULL` pour un effectif nul. Une requête avec `GROUP BY` produit une ligne par groupe. Une seconde requête peut reprendre ces résultats depuis une vue.

Une ligne à l’heure contribue à `ok` et à `n`. Une ligne en retard contribue seulement à `n`. Une heure inconnue est exclue de ces deux compteurs.

---

## Exercice 03 — Pourquoi les deux moyennes divergent-elles ?

[Énoncé de l’exercice](../../sandbox/exercices/parcours/03_weighted_rate/README.md)

---

## ETL ou ELT, où a lieu le calcul ?

Le dispatch envoie le coût `"12,40"`. L’exploitation veut additionner des montants numériques. Dans les deux approches, la règle est la même. Le moment du chargement change.

| Étape | ETL du prototype | ELT du bilan |
|---|---|---|
| 1 · Extraire | Python lit le registre. | Python lit PostgreSQL et ouvre le CSV avec DuckDB. |
| 2 | **Transformer** dans pandas, par exemple calculer les retards. | **Charger** les valeurs d’origine dans RAW. |
| 3 | **Charger** le résultat dans DuckDB. | **Transformer** en SQL dans DuckDB, par exemple convertir `"12,40"` en décimal. |

En ELT, si la règle change, on peut recalculer à partir de la copie brute conservée. L’ETL convient aussi quand une donnée doit être masquée avant d’entrer dans l’entrepôt.

[Lire la comparaison ETL et ELT de Microsoft](https://learn.microsoft.com/en-us/azure/architecture/data-guide/relational-data/etl)

---

## Repartir des quinze lignes brutes

Le prototype a utilisé un extrait déjà arbitré. Pour reproduire le bilan, repartez du [fichier complet et des référentiels](../03_preparer_donnees.html#profiler-le-csv-de-livraison). Le lanceur ouvre `transport.duckdb` à chaque exercice. Chaque script SQL se termine par un `SELECT` de contrôle.

**Limite du TP.** On remplace un même instantané à chaque exécution. Pour analyser l’historique de plusieurs exports, on conserverait chaque lot avec sa date et son identifiant, en évitant de charger deux fois le même lot.

---

## Exercice 04 — Conserver une preuve de l’export

[Énoncé de l’exercice](../../sandbox/exercices/parcours/04_raw_load/README.md)

---

## Suivre une livraison dans DuckDB

<figure class="course-diagram warehouse-flow">
<div class="diagram-pipeline">
<div class="diagram-branches">
<div class="diagram-node"><strong>PostgreSQL</strong><span>Trajets, chauffeurs, véhicules, zones</span></div>
<div class="diagram-node"><strong>Fichiers et API</strong><span>CSV du dispatch ici · Parquet ou API ailleurs</span></div>
</div>
<div class="diagram-junction" aria-hidden="true"></div>
</div>
<div class="warehouse-load">Python extrait et charge ↓</div>
<div class="diagram-node diagram-center warehouse-store"><strong>RAW · conserver</strong><span>Deux exports pour L002, valeurs d’origine</span></div>
<div class="warehouse-load">SQL ↓</div>
<div class="diagram-node diagram-center"><strong>STAGING · préparer</strong><span>Normaliser la clé, comparer les instants, tracer les rejets</span></div>
<div class="warehouse-load">↓</div>
<div class="diagram-node diagram-center"><strong>WAREHOUSE · modéliser</strong><span>Une livraison retenue, reliée à sa zone et à sa tournée</span></div>
<div class="warehouse-load">↓</div>
<div class="diagram-node diagram-center diagram-focus"><strong>DATA MART · agréger</strong><span>Une ligne par tournée pour le bilan du matin</span></div>
<figcaption>Les quatre schémas partagent le fichier transport.duckdb. Le terminal ou le notebook affiche les bilans. Un outil de reporting peut ensuite les lire.</figcaption>
</figure>

---

## Normaliser les textes avant les calculs

```sqlSELECT livraison_id, cout_chf,
       try_cast(replace(cout_chf, ',', '.') AS DECIMAL(9,2)) AS amount
FROM raw.deliveries WHERE livraison_id = 'L001';
```

Après l’exercice 04, cette lecture affiche le texte d’origine et le montant 12,40 CHF sous forme numérique. Une conversion impossible donne `NULL`. Garder la valeur brute permet d’expliquer l’échec.

`upper(trim(...))` rend les codes comparables. La macro `as_instant` contrôle la présence du fuseau avant la conversion. Gardez `source_line` pour relier chaque résultat à RAW.

---

## Exercice 05 — Rendre les valeurs comparables

[Énoncé de l’exercice](../../sandbox/exercices/parcours/05_normalize/README.md)

---

## Départager les versions sans perdre les preuves

Imaginons trois exports d’une même livraison, à 8 h, 9 h et 9 h. Si les deux derniers indiquent des coûts différents, le fichier ne dit pas lequel est correct.

```sql
SELECT delivery_id, exported_at,
       max(exported_at) OVER (PARTITION BY delivery_id) AS latest
FROM staging.typed;
```

`PARTITION BY` délimite les lignes d’une livraison. La fenêtre `OVER` inscrit ici 9 h en face de chaque version. Les trois lignes restent visibles. Un second partitionnement par livraison **et** par instant permet de compter les ex æquo.

---

## Distinguer une version ancienne d’une égalité

Une ligne dont l’instant est inférieur au maximum est ancienne. Au dernier instant, comptez les lignes qui restent. Un seul export est candidat au chargement. Plusieurs exports au même instant sont mis de côté pour vérification.

Gardez la décision sur chaque ligne afin de pouvoir expliquer les rejets.

---

## Exercice 06 — Quelle version fait foi ?

[Énoncé de l’exercice](../../sandbox/exercices/parcours/06_latest_export/README.md)

---

## Contrôler le contenu de la dernière version

Dans ce fichier, chaque export a un identifiant et un instant d’export lisibles. La promesse et la remise, elles, demandent des contrôles séparés. Une jointure gauche préserve une livraison dont la trace GPS manque.

La promesse, la remise et le coût suivent chacun une règle. L’absence de trace GPS est permise et sera visible dans la couverture.

---

## Conserver une décision dans l’audit

La table `staging.audit` a le même grain que RAW. Elle conserve une décision par ligne. Un `CASE` retient la première règle qui échoue, en commençant par celle sur les versions.

Comptez les lignes par motif et comptez aussi celles dont le motif est `NULL`. Leur somme doit retrouver le volume brut.

---

## Exercice 07 — Retrouver chaque ligne reçue

[Énoncé de l’exercice](../../sandbox/exercices/parcours/07_rejects/README.md)

---

## Du détail au bilan

Le [schéma en étoile](../02_modeliser.html#lire-une-étoile) de l’atelier relie deux dimensions au fait. Le grain répond à la question « Que représente une ligne ? ».

<figure class="course-diagram warehouse-flow">
<div class="diagram-pipeline">
<div class="diagram-branches">
<div class="diagram-node"><strong>dim_zone</strong><span>Une zone · zone_id et libellé</span></div>
<div class="diagram-node"><strong>dim_route</strong><span>Une tournée · route_id</span></div>
</div>
<div class="diagram-junction" aria-hidden="true"></div>
</div>
<div class="diagram-node diagram-center warehouse-store"><strong>fact_delivery</strong><span>Une livraison admise · clés de zone et de tournée, coût, distance, ponctualité</span></div>
<div class="warehouse-load">Regrouper par tournée ↓</div>
<div class="diagram-node diagram-center diagram-focus"><strong>mart.routes et mart.gps</strong><span>Une ligne par tournée avec des livraisons effectuées</span></div>
</figure>

---

## Vérifier le grain après une jointure

Une dimension avec deux lignes pour une même clé peut doubler un coût lors de la jointure. Contrôlez à la fois les clés, l’effectif et la somme. Pour suivre les annulations, gardez-les dans le fait avant de filtrer le bilan.

Vérifiez qu’un identifiant correspond à une seule ligne dans chaque dimension. Vous pouvez alors comparer l’effectif et le coût avant et après l’enrichissement.

---

## Exercice 08 — Construire une étoile sans multiplier les coûts

[Énoncé de l’exercice](../../sandbox/exercices/parcours/08_star_schema/README.md)

---

## Construire le bilan des tournées

Dans le fait, une livraison garde son statut. Le bilan de ponctualité filtre les livraisons effectuées, puis regroupe les lignes par tournée. Les colonnes `n` et `ok` permettent de lire le volume derrière chaque taux.

---

## Relier un taux à une décision

Un taux faible peut orienter l’enquête. Vérifiez son effectif avant de conclure. Une tournée avec un seul cas mérite une vérification complémentaire.

Pour reconstituer le taux global, calculez le quotient des deux sommes d’effectifs. Arrondissez seulement le résultat à afficher.

---

## Exercice 09 — Quelle tournée examiner demain ?

[Énoncé de l’exercice](../../sandbox/exercices/parcours/09_route_mart/README.md)

---

## Mesurer la couverture GPS

Deux livraisons effectuées coûtent 6 et 9 CHF. La première a parcouru 3 000 m. La trace de la seconde est absente.

- **Couverture GPS** = distances connues ÷ livraisons effectuées. Ici 1 ÷ 2 = 50 %.

Une distance nulle reste une mesure connue pour la couverture.

---

## Comparer des grandeurs sur le même périmètre

- **Coût observé par kilomètre** = somme des coûts retenus ÷ somme des kilomètres correspondants. Ici 6 ÷ 3 = 2 CHF/km.
- En incluant les deux coûts, on obtiendrait 15 ÷ 3 = 5 CHF/km. Le coût de la seconde livraison serait attribué au trajet de la première.

Une distance de zéro est une mesure connue. Pour ce ratio, l’exploitation ne retient que des trajets strictement positifs. Si le périmètre est vide, affichez une valeur inconnue.

---

## Exercice 10 — Combien coûte un kilomètre observé ?

[Énoncé de l’exercice](../../sandbox/exercices/parcours/10_gps_coverage/README.md)

---

## Protéger le bilan avec des tests

Un test unitaire isole un calcul. Un test d’intégration vérifie ici l’accord entre plusieurs tables du fichier construit par le pipeline.

```python
def test_example():
    assert 0.04 * 3 ** 2 == pytest.approx(0.36)
```

Après `import pytest`, ce test vérifie la pénalité avec une tolérance numérique. Dans le fichier fourni, la fixture `db` ouvre une connexion en lecture seule pour chaque test. `db.sql("SELECT 1").fetchone()[0]` extrait la valeur 1.

---

## Choisir un contrôle vérifiable

`source_line` permet de rapprocher RAW et l’audit. La clé du fait doit rester unique et les effectifs du mart doivent retrouver ceux du fait.

**Deux familles de contrôles.** Une clé unique doit le rester quel que soit le volume. Le nombre de lignes d’un fichier témoin concerne ce lot précis. Pandera peut en complément vérifier les colonnes et les types d’un DataFrame dès l’extraction.

---

## Exercice 11 — Un total juste suffit-il ?

[Énoncé de l’exercice](../../sandbox/exercices/parcours/11_pipeline_tests/README.md)

---

## Ordonner le traitement du matin

Le lanceur fournit une fonction `run_step`. Chaque appel exécute un dossier, ferme sa connexion et rend la main. Si les tests échouent, le lanceur lève une exception. Le bilan ne doit alors pas être annoncé comme valide.

```python
for number in range(1, 4):
    print(number)
```

La boucle affiche 1, 2, 3. Utilisez cette propriété pour enchaîner le traitement du lot complet, sans le prototype initial.

**Option Prefect.** Dans l’image d’orchestration de la sandbox, `from prefect import flow` puis `@flow` au-dessus de la fonction permet de suivre son exécution. Un lancement manuel ne planifie pas encore un traitement chaque matin. La version Python suffit pour le TP.

[Documentation des flux Prefect](https://docs.prefect.io/v3/concepts/flows)

---

## Vérifier les dépendances avant la restitution

**Du fichier au bilan.** RAW permet de retrouver l’original. STAGING explique chaque décision. WAREHOUSE relie les mesures aux dimensions. Le DATA MART fournit les compteurs nécessaires à l’exploitation.

| Besoin | Dans l’atelier | Autres possibilités en entreprise |
|---|---|---|
| Saisir les opérations | PostgreSQL | MySQL |
| Extraire | Python et SQLAlchemy | Airbyte |
| Stocker et calculer | DuckDB local | BigQuery, Snowflake, Redshift |
| Transformer | SQL et pandas | Modèles SQL organisés avec dbt |
| Contrôler | pytest, Pandera en option | Tests dbt, Great Expectations |
| Ordonner les étapes | Python, Prefect en option | Airflow |
| Lire le bilan | Terminal ou JupyterLab | Power BI, Tableau, Metabase |

**Repère.** pandas convient à l’exploration, à une réponse d’API ou à un prototype mathématique. Une fois le lot chargé, SQL regroupe, dédoublonne, joint et agrège les tables sur place. Le choix dépend aussi du volume, des accès et des contraintes de l’équipe.

<details><summary>Pour aller plus loin avec dbt</summary>

Trois analystes maintiennent maintenant les mêmes indicateurs. L’un modifie la définition de la ponctualité. Comment retrouver les tables à recalculer et les contrôles à relancer ?

Avec dbt, on peut organiser chaque transformation en **modèle SQL**. Une référence comme `{{ ref('fact_delivery') }}` indique que le modèle du bilan dépend du fait. dbt peut ainsi déterminer l’ordre de construction des modèles.

| Élément du projet | Exemple de contrôle |
|---|---|
| `fact_delivery` | Clé de livraison unique et renseignée |
| `dim_zone` | Chaque zone utilisée dans le fait existe |
| `mart.routes` | Aucune tournée avec plus de ponctuelles que d’évaluables |

Une requête de test qui cherche les lignes en infraction doit renvoyer zéro ligne. L’extraction PostgreSQL reste en amont. **Aucune installation de dbt n’est demandée.**

[Documentation des tests dbt](https://docs.getdbt.com/docs/build/data-tests)

</details>

---

## Exercice 12 — Rejouer le bilan du matin

[Énoncé de l’exercice](../../sandbox/exercices/parcours/12_daily_flow/README.md)

---

## QCM — ETL et ELT

Dans le traitement ELT de l’atelier, où le coût brut est-il converti ?

- **A.** Dans DuckDB après chargement dans RAW
- **B.** Dans pandas avant toute écriture
- **C.** Dans le logiciel de dispatch

<details><summary>Réponse expliquée</summary>

**A.** Le lot brut est d’abord chargé, puis transformé en SQL.

</details>

---

## QCM — Versions

Deux versions de L011 partagent la date d’export la plus récente. Où vérifier leurs coûts d’origine ?

- **A.** Dans le mart des tournées
- **B.** Dans RAW
- **C.** Dans la dimension des zones

<details><summary>Réponse expliquée</summary>

**B.** RAW garde les deux lignes et leurs valeurs d’origine.

</details>

---

## QCM — Annulations

Quelle table conserve L004 pour permettre le suivi des annulations ?

- **A.** Le bilan de ponctualité filtré sur les livraisons effectuées
- **B.** La dimension des zones
- **C.** La table de faits

<details><summary>Réponse expliquée</summary>

**C.** Le statut d’annulation reste dans le fait, avec une ponctualité inconnue.

</details>

---

## QCM — GPS

Si L006 disparaît à la jointure alors qu’elle a été livrée sans trace, que devient le dénominateur de couverture de T-B ?

- **A.** Il passe de deux livraisons à une
- **B.** Il passe de deux à trois
- **C.** Il reste à deux

<details><summary>Réponse expliquée</summary>

**A.** La couverture serait artificiellement de 100 % au lieu de 50 %.

</details>

---

## QCM — Orchestration

Quand afficher « Bilan validé » ?

- **A.** Dès que RAW est chargé
- **B.** Après l’agrégation, avant les tests
- **C.** Après la réussite des contrôles

<details><summary>Réponse expliquée</summary>

**C.** Un échec de test interrompt l’exécution avant le message de succès.

</details>
