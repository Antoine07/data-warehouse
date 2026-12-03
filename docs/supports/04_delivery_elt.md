---
marp: true
html: true
---

# Du registre au bilan du matin

À 7 h, l’exploitation de Genève doit choisir une tournée à examiner. Le dispatch a corrigé une heure après le premier export. Une trace GPS manque. Le responsable vous demande quel chiffre il peut communiquer et comment le retrouver demain.

**Votre mission.** Partez de quatre livraisons, puis traitez le lot complet. Remettez un bilan par tournée, un registre des anomalies et un avis justifié en trois phrases.

**Démarrer dans JupyterLab.** Ouvrez un terminal à la racine de l’atelier. Tapez `cd parcours`. Dans chaque dossier, lisez `README.md` et complétez le fichier indiqué. Exécutez ensuite `python run.py 01` depuis `parcours`, en changeant le numéro. Dans un notebook ouvert à cet endroit, utilisez `%run run.py 01`.

<details><summary>Syllabus · 2 h 30, dont environ 2 h de pratique</summary>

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

## Quel outil choisir ?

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

---

## 1 · Mesurer le retard avec pandas

Retrouvez le [registre de départ](../01_besoin_metier.html#1). Les quatre lignes de l’exercice sont déjà sélectionnées. Ici les heures appartiennent au même jour. À 8 h 55, il s’est écoulé 8 × 60 + 55 = 535 minutes depuis minuit.

Pour une arrivée à 14 h 03 prévue à 14 h, l’écart signé vaut 843 − 840 = 3 min. Le retard `r = max(0, écart)` vaut 3 min. Pour une arrivée en avance, il vaut zéro. Une annulation n’a aucune durée mesurable.

La pénalité fictive `P(r) = 0,04 × r²` donne 0,04 × 3² = 0,36 CHF. Le coefficient est exprimé en CHF par minute carrée. Le carré donne davantage de poids aux grands retards.

Dans le fichier fourni, `build(db)` reçoit la connexion DuckDB. La commande `CREATE OR REPLACE TABLE … AS FROM deliveries` copie le DataFrame calculé dans une table persistante.

---

## Exercice 01 — Une avance peut-elle effacer un retard ?

**8 min** · `01_delivery_delay/task.py` · `python run.py 01`

Les heures du registre sont exprimées en minutes depuis minuit. Prédisez l’écart de L001 et le retard de L003. L004 est annulée.

Dans pandas, ajoutez `gap_min` (écart signé) et `delay_min` (retard). Conservez les quatre lignes dans `staging.sample`. Montrez qu’une annulation reste distincte d’une remise à l’heure. Comparez la somme des écarts à celle des retards.

<details><summary>Deux indices si besoin</summary>

1. Soustrayez les colonnes dans le sens réel moins promis.
2. `clip(lower=0)` pose un plancher et conserve les valeurs manquantes.

</details>

---

## Exercice 02 — Dix minutes ou deux fois cinq ?

**8 min** · `02_delay_penalty/task.py` · `python run.py 02`

L’exploitation simule une pénalité `P(r) = 0,04 × r²` en CHF pour un retard r en minutes. Comparez à la main une remise en retard de 10 min et deux de 5 min.

À partir de `staging.sample`, ajoutez `penalty_chf` dans pandas et chargez `staging.scored`. Gardez toutes les colonnes. Justifiez l’effet du carré et le traitement de L004. Cette simulation ne modifie aucun coût réel.

<details><summary>Deux indices si besoin</summary>

1. Calculez chaque pénalité avant de sommer.
2. En Python, `** 2` élève une valeur au carré.

</details>

---

## 2 · Passer des observations au taux global

Une agence honore 3 promesses sur 4. Une autre en honore 1 sur 1. Quelle question posez-vous ?

| Question | Calcul | Résultat |
|---|---|---|
| Quelle part des livraisons est ponctuelle ? | (3 + 1) ÷ (4 + 1) | 80 % |
| Quel est le taux moyen d’une agence, à poids égal ? | (75 % + 100 %) ÷ 2 | 87,5 % |

Pour chaque groupe, `ok` compte les ponctuelles et `n` les évaluables. Gardez les deux compteurs pour reconstruire `100 × Σok / Σn`. Le symbole Σ demande d’additionner les groupes. Si Σn vaut zéro, le taux reste inconnu.

En SQL, `NULLIF(n, 0)` renvoie `NULL` pour un effectif nul. Une requête avec `GROUP BY` produit une ligne par groupe. Une seconde requête peut reprendre ces résultats depuis une vue.

---

## Exercice 03 — Pourquoi les deux moyennes divergent-elles ?

**10 min** · `03_weighted_rate/task.sql` · `python run.py 03`

Sur `staging.scored`, affichez pour chaque tournée le nombre de retards connus, le nombre de livraisons ponctuelles et le taux de ponctualité. Un retard nul indique une remise ponctuelle.

Comparez la moyenne simple des deux taux au taux global recalculé sur les effectifs. Rendez les deux pourcentages à une décimale et justifiez celui à communiquer. Que renvoyer si personne n’est évaluable ?

<details><summary>Deux indices si besoin</summary>

1. `count(delay_min)` ignore les valeurs absentes. `FILTER (WHERE …)` limite un agrégat.
2. Gardez les effectifs dans une vue puis protégez la division avec `NULLIF`.

</details>

---

## 3 · Repartir des quinze lignes brutes

Le prototype a utilisé un extrait déjà arbitré. Pour reproduire le bilan, repartez du [fichier complet et des référentiels](../03_preparer_donnees.html#5). Le lanceur ouvre `transport.duckdb` à chaque exercice. Chaque script SQL se termine par un `SELECT` de contrôle.

```sql
SELECT livraison_id, cout_chf,
       try_cast(replace(cout_chf, ',', '.') AS DECIMAL(9,2)) AS amount
FROM raw.deliveries WHERE livraison_id = 'L001';
```

Après l’exercice 04, cette lecture affiche le texte d’origine et le montant 12,40 CHF sous forme numérique. Une conversion impossible donne `NULL`. Garder la valeur brute permet d’expliquer l’échec.

**Limite du TP.** On remplace un même instantané à chaque exécution. Pour analyser l’historique de plusieurs exports, on conserverait chaque lot avec sa date et son identifiant, en évitant de charger deux fois le même lot.

---

## Exercice 04 — Conserver une preuve de l’export

**6 min** · `04_raw_load/task.sql` · `python run.py 04`

Passez au fichier complet. Le lanceur expose `data/deliveries.csv` sous le nom `source_file`, en texte. Il copie aussi les quatre tables PostgreSQL vers `raw.trips`, `raw.drivers`, `raw.vehicles` et `raw.zones`.

Créez `raw.deliveries` avec toutes les colonnes intactes et un numéro `source_line` qui commence à 2 (en-tête exclu). Relancez deux fois. Vérifiez le volume, les espaces de la deuxième livraison et la virgule du premier coût.

<details><summary>Deux indices si besoin</summary>

1. `CREATE OR REPLACE TABLE … AS SELECT …` remplace l’instantané.
2. Dans une lecture séquentielle simple, `row_number() OVER ()` numérote les lignes dès 1.

</details>

---

## Exercice 05 — Rendre les valeurs comparables

**12 min** · `05_normalize/task.sql` · `python run.py 05`

Complétez `staging.typed` sans perdre de ligne. Normalisez les codes (espaces de bord et casse), les trois instants et le coût en CHF à deux décimales. Une date sans fuseau, une heure absente ou un montant illisible reste `NULL`.

Montrez les valeurs de L005, L008 et L009 avant et après typage. Retrouvez le jour local de remise de L005 à Genève.

<details><summary>Deux indices si besoin</summary>

1. `upper(trim(...))` normalise une clé. `replace` harmonise le séparateur décimal.
2. Réutilisez la macro fournie pour les instants. `AT TIME ZONE 'Europe/Zurich'` donne l’heure locale d’un instant.

</details>

---

## Départager les versions sans perdre les preuves

Imaginons trois exports d’une même livraison, à 8 h, 9 h et 9 h. Si les deux derniers indiquent des coûts différents, le fichier ne dit pas lequel est correct.

```sql
SELECT delivery_id, exported_at,
       max(exported_at) OVER (PARTITION BY delivery_id) AS latest
FROM staging.typed;
```

`PARTITION BY` délimite les lignes d’une livraison. La fenêtre `OVER` inscrit ici 9 h en face de chaque version. Les trois lignes restent visibles. Un second partitionnement par livraison **et** par instant permet de compter les ex æquo.

Dans ce fichier, chaque export a un identifiant et un instant d’export lisibles. La promesse et la remise, elles, demandent des contrôles séparés. Une jointure gauche préserve une livraison dont la trace GPS manque.

---

## Exercice 06 — Quelle version fait foi ?

**10 min** · `06_latest_export/task.sql` · `python run.py 06`

Dans `staging.versions`, conservez toutes les lignes typées. Ajoutez `version_issue`. Une ligne plus ancienne vaut `version_ancienne`. Si plusieurs lignes partagent le dernier instant, marquez-les toutes `version_ambigue`. Une dernière version unique garde `NULL`.

Affichez les lignes de L002 et L011 avec les instants, les coûts et la décision. Expliquez le risque d’un choix arbitraire.

<details><summary>Deux indices si besoin</summary>

1. Comparez chaque export au maximum de sa livraison.
2. Comptez les lignes par couple identifiant et instant. Traitez les anciennes versions en premier.

</details>

---

## Exercice 07 — Retrouver chaque ligne reçue

**12 min** · `07_rejects/task.sql` · `python run.py 07`

La jointure fournie garde les lignes sans trace GPS. Complétez `staging.audit` avec un seul `reason` par ligne. Priorité au motif de version, puis aux anomalies du lot dans cet ordre : promesse inconnue, remise absente pour une livraison effectuée, coût absent ou négatif, chauffeur inconnu, distance négative.

Une ligne admise garde `NULL` comme motif. Comptez les lignes par motif, retrouvez le volume RAW et expliquez les décisions prises pour L004, L006 et L010.

<details><summary>Deux indices si besoin</summary>

1. Un `CASE` retient la première condition vraie.
2. `IS NULL` teste une absence. Une distance inconnue est autorisée.

</details>

---

## 4 · Du détail au bilan

Le [schéma en étoile](../02_modeliser.html#5) de l’atelier relie deux dimensions au fait. Le grain répond à la question « Que représente une ligne ? ».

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

Une dimension avec deux lignes pour une même clé peut doubler un coût lors de la jointure. Contrôlez à la fois les clés, l’effectif et la somme. Pour suivre les annulations, gardez-les dans le fait avant de filtrer le bilan.

---

## Exercice 08 — Construire une étoile sans multiplier les coûts

**12 min** · `08_star_schema/task.sql` · `python run.py 08`

Créez `warehouse.dim_zone(zone_id, zone_name)` depuis `raw.zones` et `warehouse.dim_route(route_id)` depuis les tournées admises. Une clé apparaît une seule fois par dimension.

Dans `warehouse.fact_delivery`, gardez les lignes admises, y compris les annulations. Conservez leurs colonnes et ajoutez `on_time`, vrai si la remise a lieu au plus tard à l’heure promise, inconnu si elle manque. Comparez l’effectif et la somme des coûts avant et après les deux jointures.

<details><summary>Deux indices si besoin</summary>

1. Regroupez les clés répétées avec `DISTINCT`. Le libellé source s’appelle `libelle`.
2. Une comparaison SQL avec `NULL` reste inconnue. Vérifiez aussi le nombre de clés distinctes.

</details>

---

## Exercice 09 — Quelle tournée examiner demain ?

**10 min** · `09_route_mart/task.sql` · `python run.py 09`

Construisez `mart.routes` au grain d’une tournée. Parmi les livraisons effectuées, exposez `route_id`, le nombre d’évaluables `n`, les ponctuelles `ok`, le taux `rate_pct` et le coût total `cost_chf`.

Classez les taux croissants. Donnez votre priorité avec deux chiffres et une réserve sur la taille des groupes. Recalculez le taux global à partir de `n` et `ok`.

<details><summary>Deux indices si besoin</summary>

1. `count(on_time)` compte les valeurs vraies et fausses.
2. Conservez les deux effectifs et arrondissez le pourcentage seulement à l’affichage.

</details>

---

## Comparer des grandeurs sur le même périmètre

Deux livraisons effectuées coûtent 6 et 9 CHF. La première a parcouru 3 000 m. La trace de la seconde est absente.

- **Couverture GPS** = distances connues ÷ livraisons effectuées. Ici 1 ÷ 2 = 50 %.
- **Coût observé par kilomètre** = somme des coûts retenus ÷ somme des kilomètres correspondants. Ici 6 ÷ 3 = 2 CHF/km.
- En incluant les deux coûts, on obtiendrait 15 ÷ 3 = 5 CHF/km. Le coût de la seconde livraison serait attribué au trajet de la première.

Une distance de zéro est une mesure connue. Pour ce ratio, l’exploitation ne retient que des trajets strictement positifs. Si le périmètre est vide, affichez une valeur inconnue.

---

## Exercice 10 — Combien coûte un kilomètre observé ?

**10 min** · `10_gps_coverage/task.sql` · `python run.py 10`

Un collègue divise tous les coûts par les seuls kilomètres connus. Repérez le biais sur T-B. Dans `mart.gps`, calculez par tournée la couverture GPS des livraisons effectuées et le coût par kilomètre sur les seules distances strictement positives.

Une distance nulle compte comme connue pour la couverture. Affichez `NULL` si aucun kilomètre n’est exploitable. Rendez les deux mesures avec leurs unités et justifiez le périmètre du numérateur.

<details><summary>Deux indices si besoin</summary>

1. Comptez séparément les distances connues et les livraisons effectuées.
2. Appliquez le même filtre aux deux sommes et convertissez les mètres en kilomètres.

</details>

---

## 5 · Protéger le bilan

Un test unitaire isole un calcul. Un test d’intégration vérifie ici l’accord entre plusieurs tables du fichier construit par le pipeline.

```python
def test_example():
    assert 0.04 * 3 ** 2 == pytest.approx(0.36)
```

Après `import pytest`, ce test vérifie la pénalité avec une tolérance numérique. Dans le fichier fourni, la fixture `db` ouvre une connexion en lecture seule pour chaque test. `db.sql("SELECT 1").fetchone()[0]` extrait la valeur 1.

**Deux familles de contrôles.** Une clé unique doit le rester quel que soit le volume. Le nombre de lignes d’un fichier témoin concerne ce lot précis. Pandera peut en complément vérifier les colonnes et les types d’un DataFrame dès l’extraction.

---

## Exercice 11 — Un total juste suffit-il ?

**12 min** · `11_pipeline_tests/test_pipeline.py` · `python run.py 11`

Le premier test ouvre la base en lecture seule. Vérifiez que chaque ligne brute apparaît une fois dans l’audit, que les clés du fait sont uniques et que la somme des effectifs du mart retrouve les livraisons évaluables du fait.

Ajoutez une valeur témoin calculée à la main pour T-B dans `mart.gps`. Faites échouer ce test en modifiant temporairement la valeur attendue, puis rétablissez-la. Rendez la cause de l’échec et les tests au vert.

<details><summary>Deux indices si besoin</summary>

1. Comparez les identifiants de ligne triés, doublons compris.
2. `fetchone()[0]` extrait un scalaire. `pytest.approx` compare des décimaux approchés.

</details>

---

## 6 · Ordonner le traitement du matin

Le lanceur fournit une fonction `run_step`. Chaque appel exécute un dossier, ferme sa connexion et rend la main. Si les tests échouent, le lanceur lève une exception. Le bilan ne doit alors pas être annoncé comme valide.

```python
for number in range(1, 4):
    print(number)
```

La boucle affiche 1, 2, 3. Utilisez cette propriété pour enchaîner le traitement du lot complet, sans le prototype initial.

**Option Prefect.** Dans l’image d’orchestration de la sandbox, `from prefect import flow` puis `@flow` au-dessus de la fonction permet de suivre son exécution. Un lancement manuel ne planifie pas encore un traitement chaque matin. La version Python suffit pour le TP.

[Documentation des flux Prefect](https://docs.prefect.io/v3/concepts/flows)

---

## Exercice 12 — Rejouer le bilan du matin

**10 min** · `12_daily_flow/flow.py` · `python run.py 12`

Le lanceur fournit `run_step(number)`. Complétez la fonction `run` pour rejouer 04 à 10 puis les contrôles 11. Affichez « Bilan validé » uniquement si tout réussit. Relancez deux fois et comparez le volume RAW, les clés et les effectifs du mart.

Simulez l’échec du test GPS, vérifiez que le message disparaît et rétablissez le test. Livrez à l’exploitation votre priorité, une réserve et le contrôle qui protège votre décision. En option, décorez `run` avec `@flow` dans l’image Prefect.

<details><summary>Deux indices si besoin</summary>

1. La borne finale de `range` est exclue. L’étape 12 ne doit jamais s’appeler elle-même.
2. Laissez remonter l’exception du contrôle. Un message placé après la boucle ne s’affiche qu’en cas de succès.

</details>

---

## Et si le projet grandissait avec dbt ?

Trois analystes maintiennent maintenant les mêmes indicateurs. L’un modifie la définition de la ponctualité. Comment retrouver les tables à recalculer et les contrôles à relancer ?

Avec dbt, on peut organiser chaque transformation en **modèle SQL**. Une référence comme `{{ ref('fact_delivery') }}` indique que le modèle du bilan dépend du fait. dbt peut ainsi déterminer l’ordre de construction des modèles.

| Élément du projet | Exemple de contrôle |
|---|---|
| `fact_delivery` | Clé de livraison unique et renseignée |
| `dim_zone` | Chaque zone utilisée dans le fait existe |
| `mart.routes` | Aucune tournée avec plus de ponctuelles que d’évaluables |

Une requête de test qui cherche les lignes en infraction doit renvoyer zéro ligne. L’extraction PostgreSQL reste en amont. **Aucune installation de dbt n’est demandée.**

[Documentation des tests dbt](https://docs.getdbt.com/docs/build/data-tests)

---

## Fiche de révision et restitution

**Du fichier au bilan.** RAW permet de retrouver l’original. STAGING explique chaque décision. WAREHOUSE relie les mesures aux dimensions. Le DATA MART fournit les compteurs nécessaires à l’exploitation.

**Avant de recommander une action**, répondez en binôme.

1. Qu’est-ce qui change entre votre prototype ETL et le traitement ELT ?
2. Comment retrouver les deux montants en conflit pour L011 ?
3. Pourquoi conserver une livraison annulée dans le fait ?
4. Quel chiffre serait faussé si L006 disparaissait à la jointure ?
5. Quel contrôle empêche d’annoncer un bilan incohérent ?

**Livrable final.** Présentez la tournée à examiner avec son taux et son effectif. Signalez une limite liée au GPS ou au faible nombre de cas. Montrez une ligne source, sa décision dans l’audit et sa contribution éventuelle au bilan. Relancez le flux devant votre binôme.
