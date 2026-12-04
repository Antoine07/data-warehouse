---
marp: true
html: true
---

# Des systèmes opérationnels à l’analyse

<figure class="course-diagram warehouse-flow warehouse-overview" aria-labelledby="warehouse-overview-caption">
  <div class="diagram-problem">
    <strong class="warehouse-overview-label">Sources de données</strong>
    <div class="diagram-branches">
      <div class="diagram-node">Systèmes métier</div>
      <div class="diagram-node">Fichiers</div>
      <div class="diagram-node">API</div>
    </div>
    <div class="diagram-junction" aria-hidden="true"></div>
  </div>
  <div class="diagram-node diagram-center">
    <strong>Intégration des données</strong>
    <span>Extraction · transformation · chargement</span>
  </div>
  <div class="warehouse-load" aria-hidden="true"><span>↓</span></div>
  <div class="diagram-node warehouse-store">
    <svg class="warehouse-overview-tables" viewBox="0 0 204 130" fill="none" aria-hidden="true">
      <defs>
        <g id="warehouse-overview-table">
          <path d="M0 64h128v4H0zM128 0h4v64h-4z" fill="#dbeaf3" stroke="#698da8" />
          <path d="M0 0h128v64H0z" fill="white" stroke="#698da8" />
          <path d="M10 9h108v12H10z" fill="#eaf3fa" />
          <path d="M10 32h108v11H10z" fill="#cfe5f5" />
          <path d="M10 9h108v45H10zM10 21h108M10 32h108M10 43h108M43 9v45M80 9v45" stroke="#8eb2cc" />
        </g>
      </defs>
      <use href="#warehouse-overview-table" transform="matrix(1 .25 -.55 .68 54 44)" />
      <use href="#warehouse-overview-table" transform="matrix(1 .25 -.55 .68 54 29)" />
      <use href="#warehouse-overview-table" transform="matrix(1 .25 -.55 .68 54 14)" />
    </svg>
    <div>
      <strong>Data warehouse</strong>
      <span class="warehouse-overview-label">Entrepôt de données</span>
      <ul>
        <li>Données réunies et harmonisées</li>
        <li>Historique conservé</li>
        <li>Tables structurées pour l’analyse</li>
      </ul>
    </div>
  </div>
  <div class="diagram-pipeline">
    <div class="diagram-junction diagram-split" aria-hidden="true"></div>
    <div class="diagram-branches" role="group" aria-label="Usages analytiques">
      <div class="diagram-node">
        <strong>Analyse directe</strong>
        <span>Requêtes SQL sur les tables de l’entrepôt</span>
      </div>
      <div class="diagram-node warehouse-mart">
        <strong>Data mart</strong>
        <span>Données organisées pour les indicateurs d’un métier</span>
      </div>
    </div>
  </div>
  <figcaption id="warehouse-overview-caption">L’entrepôt permet de comparer l’activité dans le temps. Il peut alimenter des data marts pour les tableaux de bord de différents métiers.</figcaption>
</figure>

---

## Les notions clés du cours

<dl class="course-concepts">
  <div>
    <dt>Types de données</dt>
    <dd>Les tables sont structurées, les événements JSON sont semi-structurés et les images sont non structurées.</dd>
  </div>
  <div>
    <dt>Transactionnel et analytique</dt>
    <dd>L’OLTP enregistre les opérations courantes. L’OLAP regroupe et compare les données pour l’analyse.</dd>
  </div>
  <div class="course-concepts-architectures">
    <dt>Architectures de données</dt>
    <dd>
      <ul class="course-architecture-list">
        <li><strong>Data warehouse</strong> Il rassemble des données harmonisées et conserve leur historique pour les analyses de plusieurs métiers.</li>
        <li><strong>Data mart</strong> Il organise les données utiles à une équipe, souvent à partir de l’entrepôt. Par exemple, l’équipe commerciale y retrouve les ventes par produit et par période.</li>
        <li><strong>Data lake</strong> Il stocke des données de formats variés, y compris les fichiers d’origine. Il peut fournir des données à l’entrepôt.</li>
        <li><strong>Lakehouse</strong> Il organise des tables analytiques sur le stockage d’un lac pour les interroger en SQL et gérer les mises à jour.</li>
      </ul>
    </dd>
  </div>
  <div>
    <dt>Intégration et qualité</dt>
    <dd>L’ETL transforme avant de charger. L’ELT charge avant de transformer. La zone de préparation (<em>staging</em>) sert à harmoniser les formats et à contrôler les doublons et les valeurs manquantes.</dd>
  </div>
  <div>
    <dt>Modèle en étoile</dt>
    <dd>Le grain définit ce que représente une ligne. Les faits portent les mesures et les dimensions donnent les axes d’analyse.</dd>
  </div>
  <div>
    <dt>Indicateurs</dt>
    <dd>Les requêtes SQL regroupent les données par période ou par catégorie pour calculer des indicateurs, comme une somme ou un taux.</dd>
  </div>
  <div>
    <dt>Tests et orchestration</dt>
    <dd>Les tests vérifient les résultats. L’orchestration organise l’exécution des étapes du traitement dans le bon ordre.</dd>
  </div>
</dl>

---

## Quelle tournée examiner en premier ?

Vous êtes responsable d’exploitation à Genève. Voici un extrait du registre du 1er décembre. Chaque ligne représente une livraison prévue. Les heures sont locales et la ligne L002 reprend le dernier export.

| Livraison | Tournée | Heure promise | Heure réelle | Coût en CHF |
| --- | --- | --- | --- | ---: |
| L001 | T-A | 09 h 00 | 08 h 55 | 12,40 |
| L002 | T-A | 09 h 30 | 09 h 40 | 15,10 |
| L003 | T-B | 10 h 00 | 10 h 00 | 9,50 |
| L004 | T-B | 11 h 00 | Annulée | 0,00 |

---

## Calculer l’écart et le retard en minutes

Pour L001, le colis arrive à 08 h 55, cinq minutes avant 09 h 00. Son **écart** vaut −5 min, son **retard** vaut 0 min et la promesse est tenue.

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

La livraison `L005` est enregistrée le 30 novembre à `23:20 UTC`. À Genève, il est alors `00:20` le 1er décembre. Un regroupement journalier utilise la date locale annoncée dans la définition de l’indicateur.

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

## QCM — Question 1

Quel niveau d’observation choisit-on ?

- **A.** Le chauffeur
- **B.** La livraison
- **C.** Le véhicule

<details><summary>Réponse expliquée</summary>

**B.** Chaque livraison est un événement qui peut être relié à une tournée.

</details>

---

## QCM — Question 2

Une livraison effectuée exactement à l’heure promise est-elle à l’heure ?

- **A.** Oui
- **B.** Non
- **C.** Cela dépend de la zone

<details><summary>Réponse expliquée</summary>

**A.** La règle inclut l’égalité avec l’heure promise.

</details>

---

## QCM — Question 3

Quelle unité utilise le champ `distance_m` ?

- **A.** Le kilomètre
- **B.** Le centimètre
- **C.** Le mètre

<details><summary>Réponse expliquée</summary>

**C.** On divise la distance par `1 000` pour l’afficher en kilomètres.

</details>

---

## QCM — Question 4

Quel champ rapproche les trajets et le dispatch ?

- **A.** Le coût
- **B.** Le jour
- **C.** L’identifiant de livraison

<details><summary>Réponse expliquée</summary>

**C.** L’identifiant désigne le même événement dans les deux sources.

</details>

---

## QCM — Question 5

Une tournée a zéro livraison évaluable. Quelle ponctualité afficher ?

- **A.** 0 %
- **B.** Sans observation
- **C.** 100 %

<details><summary>Réponse expliquée</summary>

**B.** Le rapport est indéfini lorsque son dénominateur vaut zéro.

</details>

---

## QCM — Question 6

Où comparer la ponctualité par zone sur plusieurs mois ?

- **A.** Dans l’entrepôt
- **B.** Dans l’écran de saisie de tournée
- **C.** Dans un seul événement GPS

<details><summary>Réponse expliquée</summary>

**A.** L’entrepôt rassemble un historique adapté aux comparaisons sur plusieurs périodes.

</details>

---

## QCM — Question 7

Comment qualifier un événement GPS envoyé sous forme d’objet JSON à champs facultatifs ?

- **A.** Structuré en tableau
- **B.** Semi-structuré
- **C.** Non structuré

<details><summary>Réponse expliquée</summary>

**B.** Les clés décrivent les champs, qui peuvent être imbriqués ou facultatifs.

</details>

---

## QCM — Question 8

Que lance Docker Compose pendant cet atelier ?

- **A.** Les calculs métier
- **B.** Les corrections du cours
- **C.** PostgreSQL et JupyterLab

<details><summary>Réponse expliquée</summary>

**C.** Le fichier Compose déclare les deux services de l’atelier.

</details>
