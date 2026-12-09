---
marp: true
html: true
---

# Quelle tournée examiner en premier ?

Vous êtes responsable d’exploitation à Genève. Voici un extrait du registre du 1er décembre. Chaque ligne représente une livraison prévue. Les heures sont locales et la ligne L002 reprend le dernier export.

| Livraison | Tournée | Heure promise | Heure réelle | Coût en CHF |
| --- | --- | --- | --- | ---: |
| L001 | T-A | 09 h 00 | 08 h 55 | 12,40 |
| L002 | T-A | 09 h 30 | 09 h 40 | 15,10 |
| L003 | T-B | 10 h 00 | 10 h 00 | 9,50 |
| L004 | T-B | 11 h 00 | Annulée | 0,00 |

---

## Calculer l’écart et le retard en minutes

Une livraison est **évaluable** si elle est effectuée et que les deux heures sont connues. Calculez l’**écart signé** en soustrayant l’heure promise à l’heure réelle. Le **retard** est la partie positive de cet écart. La livraison est ponctuelle quand l’écart est inférieur ou égal à zéro.

Par exemple, une arrivée à 13 h 57 pour 14 h 00 donne un écart de −3 min, un retard nul et une promesse tenue.

---

## Exercice — Compléter le registre

[Énoncé de l’exercice](../../sandbox/exercices/01_besoin_metier/01_registre/README.md)

---

## Comparer T-A et T-B

On compare la ponctualité et le coût par livraison effectuée. Vérifiez le périmètre de chaque dénominateur dans le calcul de T-B.

| Tournée | Ponctualité | Coût total | Coût moyen par livraison effectuée |
| --- | --- | ---: | --- |
| T-A | 1 sur 2 = 50 % | 27,50 CHF | (12,40 + 15,10) / 2 = 13,75 CHF |
| T-B | 1 sur 1 = 100 % | 9,50 CHF | 9,50 / 1 = 9,50 CHF |

Sur cet extrait, T-A concentre l’unique retard et présente le coût moyen le plus élevé. On peut commencer l’enquête par cette tournée. Pour savoir si l’écart se répète, il faut d’autres journées : le 100 % de T-B repose sur une seule livraison évaluable.

---

## Reconstituer les indicateurs du transporteur

- **Ponctualité des livraisons** = (1 + 1) / (2 + 1) = 2/3, soit **66,7 %**.
- **Coût moyen par livraison effectuée** = (27,50 + 9,50) / (2 + 1) = 37,00 / 3, soit **12,33 CHF**.
- **Moyenne des taux des deux tournées** = (50 % + 100 %) / 2 = **75 %**. Chaque tournée pèse autant dans cette moyenne. Pour mesurer la ponctualité des livraisons, chaque livraison évaluable doit peser autant.

---

## Exercice — Calculer un taux d’annulation

[Énoncé de l’exercice](../../sandbox/exercices/01_besoin_metier/02_annulations/README.md)

---

## Qu’est-ce qu’un Data Warehouse ?

Vous devez refaire ces calculs chaque lundi, par tournée, par zone et par mois. Quels champs conserver pour pouvoir changer de regroupement ?

- **Grain** — Une ligne représente une livraison.
- **Mesures** — Le coût et le retard en minutes décrivent chaque livraison.
- **Dimensions** — La date, la tournée et la zone permettent de regrouper les livraisons.

Un **Data Warehouse**, ou **entrepôt de données**, réunit des données de plusieurs sources et conserve leur historique pour l’analyse. On y harmonise les identifiants, les dates et les unités pour pouvoir comparer des périodes, des zones ou des tournées.

| Usage | Exemple en logistique |
| --- | --- |
| **Transactionnel (OLTP)** — Enregistrer les opérations au fil de la journée | Le dispatch saisit une livraison ou corrige son statut. |
| **Analytique (OLAP)** — Regrouper et comparer des données historiques | L’exploitation calcule le taux de ponctualité par semaine et par zone sur plusieurs mois. |

Dans l’atelier, PostgreSQL héberge les tables sources, les données préparées et le modèle analytique. Extraire les données, les transformer et les charger constitue un **ETL**. [Présentation d’un entrepôt de données](https://aws.amazon.com/fr/what-is/data-warehouse/)

---

## Les architectures autour de l’entrepôt

| Architecture | À quoi elle sert | Exemple en logistique |
| --- | --- | --- |
| **Data mart** | Servir les analyses d’un métier ou d’une équipe, souvent à partir d’un entrepôt commun | Mettre à disposition de l’exploitation les seules données utiles au suivi des tournées. |
| **Data lake** ou lac de données | Stocker des données variées, y compris dans leur format d’origine, pour plusieurs usages | Conserver des exports de livraison, des événements GPS et des photos de remise. |
| **Lakehouse** | Organiser des tables sur le stockage d’un lac pour effectuer des analyses SQL et gérer leurs mises à jour | Interroger l’historique des trajets et des livraisons dans des tables construites sur le lac. |

Notre projet construit un **entrepôt relationnel** pour suivre les livraisons. [Data mart](https://aws.amazon.com/fr/what-is/data-mart/) · [Lac de données](https://aws.amazon.com/fr/what-is/data-lake/) · [Lakehouse](https://docs.databricks.com/aws/en/lakehouse/)

---

## Exercice — Choisir où conserver chaque donnée

[Énoncé de l’exercice](../../sandbox/exercices/01_besoin_metier/03_architectures/README.md)

---

## Les décisions à outiller

- **Planification** — Dans quelles zones les retards se répètent-ils à une même heure ? Où tester un créneau différent ?
- **Flotte** — Sur quelles tournées le coût par livraison est-il le plus élevé ? Quel type de véhicule comparer sur des tournées comparables ?
- **Trajets** — Où observe-t-on à la fois un kilométrage élevé et des retards ? Quelles tournées faut-il examiner avant de modifier leurs étapes ?

Chaque comparaison indique sa période, le volume de livraisons et la couverture des distances. Un écart observé sert à orienter l’enquête.

---

## Recenser les sources

| Source | Champs utiles | Questions à vérifier |
| --- | --- | --- |
| Export du dispatch `data/deliveries.csv` | Identifiant, tournée, statut, heures, coût, date d’export | Comment reconnaître une nouvelle version ? Quelle horloge fait foi ? |
| PostgreSQL `sources.trajets` | Identifiant de livraison et distance observée en mètres | Toutes les livraisons ont-elles une trace ? Que mesure la distance ? |
| PostgreSQL `sources.chauffeurs`, `sources.vehicules`, `sources.zones` | Codes, agence, type de véhicule et coordonnées de zone | Quels codes sont valides ? Quelle est la précision des coordonnées ? |

**Clé de rapprochement** — L’identifiant de livraison relie le dispatch au trajet. Les codes chauffeur, véhicule et zone relient le dispatch aux référentiels correspondants.

---

## Exercice — Cadrer la décision du transporteur

[Énoncé de l’exercice](../../sandbox/exercices/01_besoin_metier/04_fiche_cadrage/README.md)

---

## Écrire la règle de chaque indicateur

| Indicateur | Calcul dans ce cours | Périmètre |
| --- | --- | --- |
| Coût par livraison | Somme des coûts ÷ nombre de livraisons | Livraisons effectuées, coûts connus en CHF |
| Ponctualité | Livraisons effectuées à l’heure ÷ livraisons évaluables | Une livraison est à l’heure si son horodatage réel est inférieur ou égal à l’heure promise |
| Retard | Écart entre l’heure réelle et l’heure promise, ramené à zéro en cas d’avance | Minutes, pour une livraison évaluable |
| Couverture des distances | Livraisons avec une distance renseignée et valide ÷ livraisons effectuées | Le kilométrage affiché porte sur les trajets couverts |

Pour une comparaison par jour, la période se lit sur la **date promise à Genève**. Si le dénominateur vaut zéro, on affiche « sans observation ».

---

## Lire le temps et la géographie

Un événement daté du 10 janvier à `23:45 UTC` se lit le 11 janvier à `00:45` à Genève. Un regroupement journalier utilise la date locale annoncée dans la définition de l’indicateur.

Les points de latitude et de longitude représentent des **zones** du cas. Une distance observée de `3 200 m` correspond à `3,2 km`. Pour comparer des tournées, on distingue la distance attribuée à chaque livraison, le coût associé et le nombre de trajets effectivement mesurés.

Pour tester une nouvelle tournée, le transporteur tient aussi compte des créneaux, de la capacité des véhicules et du temps de service aux arrêts.

---

## Exercice — Mesurer la couverture GPS

[Énoncé de l’exercice](../../sandbox/exercices/01_besoin_metier/05_couverture/README.md)

---

## Reconnaître la structure des données

| Famille | Comment la reconnaître | Exemple en logistique |
| --- | --- | --- |
| **Structurées** | Des lignes et des champs réguliers, dont on connaît le sens et le type | Le registre CSV des livraisons et la table PostgreSQL des véhicules. |
| **Semi-structurées** | Des champs nommés, parfois imbriqués ou facultatifs | Un événement GPS en JSON avec une heure et une position. |
| **Non structurées** | Le contenu demande une interprétation avant d’en tirer des champs exploitables | Une photo de remise du colis. |

Dans le registre de l’atelier, le coût est **numérique**, l’heure promise est **temporelle** et le statut est **catégoriel**. Le référentiel des zones ajoute des coordonnées **géographiques**. Ces distinctions déterminent les contrôles utiles, comme vérifier une unité ou conserver le fuseau d’un horaire. [Structure des données](https://aws.amazon.com/compare/the-difference-between-structured-data-and-unstructured-data/)

---

## Les outils et les gestes à maîtriser

| Outil | Ce que vous ferez pendant les TP |
| --- | --- |
| **Docker Compose** | Lancer les deux services de l’atelier, vérifier leur état et les arrêter à la fin du travail. |
| **PostgreSQL et `psql`** | Consulter la base et ses tables, puis créer le modèle avec ses clés et ses contraintes. `psql` est le client en ligne de commande. |
| **SQL** | Sélectionner des champs, joindre des tables et calculer des indicateurs par tournée ou par zone. |
| **Python et pandas** | Lire les sources, convertir les horaires, traiter les doublons et justifier les rejets. |
| **Psycopg et SQLAlchemy** | Relier Python à PostgreSQL. Psycopg est le pilote. SQLAlchemy peut s’appuyer sur lui pour faciliter les lectures et les écritures avec pandas. |
| **JupyterLab** | Exécuter des cellules Python et inspecter les résultats intermédiaires dans un notebook. |

Le TP propose SQLAlchemy comme option. On peut aussi ouvrir une connexion directement avec Psycopg. [Documentation Docker Compose](https://docs.docker.com/compose/) · [Prise en main de JupyterLab](https://jupyterlab.readthedocs.io/en/stable/getting_started/overview.html)

---

## Exercice — Relier les outils à une tâche

[Énoncé de l’exercice](../../sandbox/exercices/01_besoin_metier/06_outils/README.md)

---

## Passer du registre à une table SQL

Ouvrez le [bac à sable](../index.html#atelier), puis lancez le client depuis la racine du dépôt.

```sh
docker compose -f docker/compose.yaml exec postgres psql -U student -d formation
```

Dans `psql`, créez cette vue temporaire des quatre livraisons. Elle dure le temps de votre connexion. Les heures sont locales et les quatre lignes concernent le même jour.

```sql
CREATE OR REPLACE TEMP VIEW registre_atelier
    (livraison, tournee, statut, promise, reelle, cout_chf) AS
VALUES
    ('L001', 'T-A', 'LIVREE',  TIME '09:00', TIME '08:55', 12.40),
    ('L002', 'T-A', 'LIVREE',  TIME '09:30', TIME '09:40', 15.10),
    ('L003', 'T-B', 'LIVREE',  TIME '10:00', TIME '10:00',  9.50),
    ('L004', 'T-B', 'ANNULEE', TIME '11:00', NULL,          0.00);
```

---

## Retrouver la feuille de calcul avec GROUP BY

Après avoir créé `registre_atelier`, calculez un résultat par tournée. `WHERE` garde les livraisons effectuées. `GROUP BY` forme un groupe par tournée. `COUNT(reelle <= promise)` compte les comparaisons connues, y compris celles qui valent faux.

```sql
SELECT tournee,
       COUNT(reelle <= promise) AS evaluables,
       COUNT(*) FILTER (WHERE reelle <= promise) AS ponctuelles,
       ROUND(100.0 * COUNT(*) FILTER (WHERE reelle <= promise)
             / NULLIF(COUNT(reelle <= promise), 0), 1) AS ponctualite_pct,
       ROUND(AVG(cout_chf), 2) AS cout_moyen_chf
FROM registre_atelier
WHERE statut = 'LIVREE'
GROUP BY tournee
ORDER BY tournee;
```

| Tournée | Évaluables | Ponctuelles | Ponctualité | Coût moyen |
| --- | ---: | ---: | ---: | ---: |
| T-A | 2 | 1 | 50,0 % | 13,75 CHF |
| T-B | 1 | 1 | 100,0 % | 9,50 CHF |

L’égalité inclut L003 parmi les ponctuelles. Pour comparer le résultat global à votre feuille, retirez `tournee,` du SELECT et les clauses `GROUP BY` et `ORDER BY`, puis terminez la requête après le filtre sur le statut.

---

## Exercice — Lire un référentiel en SQL

[Énoncé de l’exercice](../../sandbox/exercices/01_besoin_metier/07_zones_sql/README.md)

---

## Projet fil rouge — Le cadrage attendu

**Utilisateur** — Le responsable d’exploitation du transporteur.

**Livrable** — Reprendre la fiche de cadrage. Y préciser les indicateurs retenus, leurs unités et leurs périmètres. Ajouter la source de chaque champ, la couverture des mesures et un calcul de référence vérifiable à la main.

**Validation** — Une autre équipe retrouve le même dénominateur et les mêmes valeurs sur l’extrait. Elle sait aussi quelles données demander avant d’évaluer une optimisation de tournée.

---

## Vérifier le périmètre avant de modéliser

- Compter les annulations dans le dénominateur de la ponctualité.
- Présenter un taux sans le nombre de livraisons évaluables.
- Attribuer une distance nulle à une trace GPS manquante.
- Comparer des jours UTC à des jours d’exploitation à Genève.
- Tirer une conclusion sur un véhicule à partir d’une seule tournée.

Les décisions d’exploitation déterminent les indicateurs. Leurs règles de calcul déterminent les champs, le grain et les clés nécessaires. Le modèle du prochain chapitre s’appuie sur cette fiche.

<details><summary>Fiche de révision</summary>

- **Entrepôt de données** — Plusieurs sources harmonisées et un historique organisé pour l’analyse.
- **Outils** — SQL interroge les tables PostgreSQL. Python et pandas préparent les données de l’atelier.
- **Grain métier** — L’unité observée ici est la livraison. Une tournée regroupe plusieurs livraisons.
- **Indicateur** — Une définition précise l’unité, le périmètre, la date et les règles d’inclusion.
- **Source** — L’export du dispatch, les trajets et les référentiels se rapprochent par des identifiants.
- **Cas d’usage** — Un transporteur compare ses zones et ses tournées pour cibler des actions de planification.

</details>

<details><summary>Questions de révision</summary>

1. Quel rapport entre une livraison et une tournée ?
2. Quelle date sert au découpage journalier ?
3. Quel est le dénominateur du taux de ponctualité ?
4. Que renseigne le taux de couverture GPS ?
5. Quelle décision peut suivre un retard récurrent dans un créneau ?
6. Quel usage de l’entrepôt demande de conserver un historique ?
7. À quoi servent les clauses `SELECT`, `FROM` et `WHERE` ?

</details>

---

## Exercice — Définir une comparaison entre zones

[Énoncé de l’exercice](../../sandbox/exercices/01_besoin_metier/08_comparaison_zones/README.md)

---

## QCM — Cadrer une décision

Par quoi commencer pour construire un indicateur qui aide un responsable à agir ?

- **A.** Définir la décision à éclairer et la population concernée.
- **B.** Choisir les couleurs et les axes d’un graphique.
- **C.** Sélectionner toutes les colonnes disponibles dans les sources.

<details><summary>Réponse expliquée</summary>

**A.** La décision fixe les observations utiles et la façon de calculer l’indicateur.

</details>

---

## QCM — Périmètre d’un indicateur

Quelles informations rendent un taux comparable entre deux équipes ?

- **A.** La même règle de calcul, une période définie et un périmètre comparable.
- **B.** Le même nombre de décimales et le même ordre de présentation.
- **C.** Deux volumes identiques, même si les critères d’inclusion changent.

<details><summary>Réponse expliquée</summary>

**A.** Un taux décrit ses observations. La période et les critères d’inclusion donnent un sens à la comparaison.

</details>

---

## QCM — Data Warehouse

Quel besoin justifie de construire un Data Warehouse ?

- **A.** Saisir les opérations quotidiennes au moment où elles ont lieu.
- **B.** Conserver des fichiers de types variés dans leur forme brute.
- **C.** Réunir des données harmonisées de plusieurs sources et analyser leur historique.

<details><summary>Réponse expliquée</summary>

**C.** Un entrepôt structure les données pour que des analyses comparables soient possibles sur plusieurs sources et périodes.

</details>

---

## QCM — Historique analytique

Que doit-on conserver pour recalculer un indicateur sur une période passée ?

- **A.** La dernière valeur de l’indicateur et le titre du tableau de bord.
- **B.** Les observations datées et les versions utiles pour la période.
- **C.** La dernière version de chaque ligne, avec la date de sa dernière lecture.

<details><summary>Réponse expliquée</summary>

**B.** Les dates et les versions utiles permettent de retrouver les observations valables pour la période analysée.

</details>

---

## QCM — OLTP

Parmi ces opérations, laquelle relève d’un usage OLTP ?

- **A.** Comparer les volumes de réservation par mois sur deux ans.
- **B.** Enregistrer une réservation au moment où elle est faite.
- **C.** Calculer le taux de remplissage moyen de chaque agence.

<details><summary>Réponse expliquée</summary>

**B.** Un système transactionnel enregistre les opérations courantes, telles que la création ou la modification d’une réservation.

</details>

---

## QCM — OLAP

Quel besoin correspond à un usage OLAP ?

- **A.** Modifier les coordonnées d’un client.
- **B.** Enregistrer un paiement à la caisse.
- **C.** Comparer des volumes historiques par mois et par région.

<details><summary>Réponse expliquée</summary>

**C.** L’OLAP utilise les données structurées pour analyser et agréger des volumes selon différents axes.

</details>

---

## QCM — Data lake

Où peut-on conserver des fichiers CSV, des photos et des événements JSON dans leurs formats d’origine ?

- **A.** Dans un data mart d’indicateurs.
- **B.** Dans un data lake.
- **C.** Dans une table de faits déjà agrégée.

<details><summary>Réponse expliquée</summary>

**B.** Un data lake peut accueillir des données de formats variés, y compris les fichiers bruts.

</details>

---

## QCM — Data mart

Une équipe veut consulter un ensemble de données préparées pour ses seules questions de pilotage. Quel composant répond à ce besoin ?

- **A.** Un lac qui rassemble tous les fichiers reçus.
- **B.** Un data mart ciblé sur son métier.
- **C.** La base transactionnelle qui enregistre les opérations courantes.

<details><summary>Réponse expliquée</summary>

**B.** Un data mart regroupe des données destinées à un usage analytique précis. Il peut prendre la forme de tables ou de vues de l’entrepôt.

</details>

---

## QCM — Lakehouse

Qu’apporte un lakehouse au stockage d’un data lake ?

- **A.** Des tables gérées sur le stockage du lac et interrogeables en SQL.
- **B.** L’obligation de conserver uniquement des images et des documents.
- **C.** Un tableau de bord dédié à un seul service.

<details><summary>Réponse expliquée</summary>

**A.** L’architecture lakehouse permet de gérer et d’analyser des tables directement sur le stockage du lac.

</details>

---

## QCM — Clé de rapprochement

Deux sources décrivent les mêmes événements. Qu’est-ce qui permet de rapprocher leurs lignes de façon fiable ?

- **A.** La position de chaque ligne dans son export.
- **B.** Une date commune à plusieurs événements.
- **C.** Un identifiant d’événement commun, après harmonisation si besoin.

<details><summary>Réponse expliquée</summary>

**C.** La clé de rapprochement désigne la même observation dans les deux sources, indépendamment de l’ordre des lignes.

</details>

---

## QCM — Unité de comparaison

Deux sources expriment une distance en kilomètres et en mètres. Quelle préparation permet de comparer ces distances ?

- **A.** Convertir les valeurs vers une unité commune.
- **B.** Conserver les nombres reçus et renommer les deux colonnes `distance`.
- **C.** Arrondir les nombres sans modifier leur unité.

<details><summary>Réponse expliquée</summary>

**A.** Une comparaison numérique a un sens lorsque les mesures sont exprimées dans la même unité.

</details>

---

## QCM — Écart et retard

Une livraison arrive sept minutes avant l’heure promise. Quelles valeurs prennent l’écart signé et le retard selon les définitions du cours ?

- **A.** Écart de 0 minute et retard de −7 minutes.
- **B.** Écart de 7 minutes et retard de 7 minutes.
- **C.** Écart de −7 minutes et retard de 0 minute.

<details><summary>Réponse expliquée</summary>

**C.** L’écart signé soustrait l’heure promise de l’heure réelle. Le retard retient la partie positive de cet écart.

</details>

---

## QCM — Dénominateur de ponctualité

Pour mesurer la ponctualité des livraisons, quelles lignes faut-il compter au dénominateur ?

- **A.** Les livraisons effectuées dont les deux horaires sont connus.
- **B.** Uniquement les livraisons déclarées à l’heure.
- **C.** Toutes les livraisons prévues, y compris celles dont on ne peut évaluer la ponctualité.

<details><summary>Réponse expliquée</summary>

**A.** Le taux rapporte les livraisons à l’heure au total des livraisons dont la ponctualité est évaluable.

</details>

---

## QCM — Taux global

Deux sites ont des effectifs très différents. Comment reconstruire le taux global à partir de leurs numérateurs et dénominateurs ?

- **A.** Faire la moyenne simple des pourcentages des deux sites.
- **B.** Additionner les numérateurs et les dénominateurs, puis faire le rapport.
- **C.** Additionner les pourcentages des deux sites.

<details><summary>Réponse expliquée</summary>

**B.** Le rapport des sommes donne le même poids à chaque observation évaluable.

</details>

---

## QCM — Couverture d’une mesure

Quand on compare les distances observées, pourquoi afficher également la couverture des mesures ?

- **A.** Pour remplacer les distances manquantes par la distance moyenne.
- **B.** Pour connaître la part des opérations qui ont une distance supérieure à la moyenne.
- **C.** Pour savoir quelle part des opérations a effectivement été mesurée.

<details><summary>Réponse expliquée</summary>

**C.** La couverture indique la proportion d’observations pour lesquelles la mesure est disponible et valide.

</details>
