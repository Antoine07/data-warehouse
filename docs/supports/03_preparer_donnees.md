---
marp: true
html: true
---

# Préparer les livraisons pour l’entrepôt

Le modèle attend une ligne par livraison. L’export terrain contient plusieurs versions, des heures écrites dans différents fuseaux et des valeurs à vérifier. Le lot préparé doit pouvoir être contrôlé ligne par ligne.

| Étape | Entrée | Résultat vérifiable |
| --- | --- | --- |
| Profiler | CSV brut, traces et référentiels | Colonnes, types attendus, valeurs absentes, versions concurrentes |
| Normaliser et contrôler | Horaires, codes, coûts et distances | Une livraison valide par identifiant et un motif par ligne rejetée |
| Écrire en `staging` | Lignes préparées et rejets | Deux tables du même lot, chargées ensemble dans une transaction |

`staging` est la **zone de préparation** PostgreSQL. Les fichiers bruts et les tables du schéma `sources` permettent de retrouver la donnée d’origine.

Ici, vous préparez le lot avec pandas et le chargez dans PostgreSQL. Dans « Du registre au bilan du matin », vous pratiquerez l’ELT sur les livraisons en chargeant les sources brutes et en écrivant les transformations SQL dans DuckDB.

Une annulation peut rester dans le lot avec une heure de remise absente. La trace GPS est facultative. Les codes chauffeur, véhicule et zone doivent correspondre à leurs référentiels.

---

## Suivre une ligne de la source au lot préparé

<figure class="course-diagram diagram-pipeline" aria-labelledby="flux-legende">
  <div class="diagram-branches">
    <div class="diagram-node"><strong>CSV du dispatch</strong><span>Versions, statuts, heures et coûts</span></div>
    <div class="diagram-node"><strong>PostgreSQL</strong><span>Distances GPS et référentiels</span></div>
  </div>
  <div class="diagram-junction" aria-hidden="true"></div>
  <div class="diagram-node diagram-focus diagram-center"><strong>Rapprocher et contrôler</strong><span>Identifiant, dernière version, formats et règles de qualité</span></div>
  <div class="diagram-junction diagram-split" aria-hidden="true"></div>
  <div class="diagram-branches">
    <div class="diagram-node"><strong>Livraisons préparées</strong><span>Une ligne par livraison retenue</span></div>
    <div class="diagram-node diagram-review"><strong>Rejets expliqués</strong><span>Numéro de ligne du CSV et motif</span></div>
  </div>
  <figcaption id="flux-legende">Les deux résultats sont écrits ensemble dans PostgreSQL, dans le schéma <code>staging</code>.</figcaption>
</figure>

---

## Exercice — Choisir où va chaque ligne

[Énoncé de l’exercice](../../sandbox/exercices/03_preparer_donnees/01_decisions_qualite/README.md)

---

## Profiler le CSV de livraison

```python
import pandas as pd

brutes = pd.read_csv("/atelier/data/deliveries.csv", dtype="string", keep_default_na=False)
cles = brutes["livraison_id"].str.strip().str.upper()

print(len(brutes))
print(cles.value_counts().loc[lambda comptages: comptages > 1])
```

`dtype="string"` garde les codes et les textes dans leur forme brute. La conversion des dates et des coûts suit des règles choisies. `str.strip()` enlève les espaces en bordure, puis `str.upper()` unifie la casse des identifiants du cas.

Le premier affichage donne le volume brut. Le second permet d’examiner les identifiants qui se répètent après normalisation.

---

## Normaliser les formats, puis appliquer les règles

| Exemple brut | Préparation | Règle retenue |
| --- | --- | --- |
| `"12,40"` | `12.40` en décimal | Montant positif ou nul en CHF, avec au plus deux décimales |
| `" x012 "` | `X012` | Codes comparés sans espaces de bord et en majuscules |
| `3200` dans `distance_m` | `3200 m`, soit `3,2 km` | Distance en mètres dans la base |
| Trace GPS absente | Distance inconnue | La livraison est exploitable avec un indicateur de couverture |
| Distance négative | Rejet `distance_negative` | Une distance observée doit être positive ou nulle |

Les points de zone utilisent latitude puis longitude. Vérifier aussi les bornes de chaque coordonnée, la zone de référence et les unités avant toute analyse géographique.

---

## Exercice — Mesurer l’effet de la normalisation

[Énoncé de l’exercice](../../sandbox/exercices/03_preparer_donnees/02_profiler_codes/README.md)

---

## Lire PostgreSQL avec pandas et SQLAlchemy

```python
import pandas as pd
from sqlalchemy import create_engine

engine = create_engine(
    "postgresql+psycopg://student:student@postgres:5432/formation"
)

trajets = pd.read_sql(
    "SELECT livraison_id, distance_m FROM sources.trajets ORDER BY livraison_id",
    engine,
)
print(trajets.head())
```

**Fonctionnement** — `create_engine` prépare l’accès à la base `formation`. L’URL `postgresql+psycopg` choisit PostgreSQL comme dialecte et Psycopg comme pilote. `pd.read_sql` exécute la requête et retourne un `DataFrame` de deux colonnes.

Depuis JupyterLab, `postgres` est le nom du service Compose. Depuis l’ordinateur qui héberge Docker, utilisez `127.0.0.1` et le port publié. En fin de script, libérez le moteur avec `engine.dispose()`.

---

## SQLAlchemy et Psycopg ont des rôles distincts

| Outil | Rôle dans l’atelier | Usage |
| --- | --- | --- |
| **Psycopg** | Pilote Python qui communique avec PostgreSQL | Ouvrir une connexion, exécuter du SQL, lire les lignes et gérer une transaction |
| **SQLAlchemy Core** | Couche qui s’appuie sur le pilote et gère les connexions | Partager un moteur avec pandas, ouvrir une connexion ou une transaction |
| **pandas** | Bibliothèque de traitement tabulaire | Lire avec `read_sql`, préparer les données, écrire avec `to_sql` |

Pour le TP, choisissez **SQLAlchemy ou Psycopg direct**. Avec Psycopg direct, utilisez un curseur, construisez le `DataFrame` à partir des lignes et faites les écritures par `executemany` avec des paramètres SQL. Les contrôles du lot sont identiques.

<details><summary>Lire la même table avec Psycopg direct</summary>

```python
import pandas as pd
import psycopg

with psycopg.connect("postgresql://student:student@postgres:5432/formation") as connexion:
    with connexion.cursor() as curseur:
        curseur.execute(
            "SELECT livraison_id, distance_m FROM sources.trajets ORDER BY livraison_id"
        )
        colonnes = [colonne.name for colonne in curseur.description]
        trajets = pd.DataFrame(curseur.fetchall(), columns=colonnes)
```

Le pilote renvoie les lignes et la description des colonnes. Le bloc `with` ferme la connexion en sortie.

</details>

[Documentation pandas](https://pandas.pydata.org/docs/reference/api/pandas.read_sql.html) · [Dialecte Psycopg de SQLAlchemy](https://docs.sqlalchemy.org/en/20/dialects/postgresql.html#module-sqlalchemy.dialects.postgresql.psycopg)

---

## Exercice — Repérer les distances négatives

[Énoncé de l’exercice](../../sandbox/exercices/03_preparer_donnees/03_filtrer_trajets/README.md)

---

## Comparer deux heures sur la même échelle

Pour une livraison de démonstration, la promesse est à `14:00+01:00` et la remise à `13:07Z`. `Z` indique UTC.

```python
heures = pd.Series(["2026-01-10T14:00:00+01:00", "2026-01-10T13:07:00Z"])
utc = pd.to_datetime(heures, format="ISO8601", utc=True)
ecart = (utc.iloc[1] - utc.iloc[0]).total_seconds() / 60
print(ecart)
```

La promesse vaut `13:00 UTC`. L’écart est de **7 minutes**. Pour obtenir le jour métier, convertissez l’instant vers `Europe/Zurich` avant d’extraire sa date. Un instant en fin de journée UTC peut se lire le lendemain à Genève.

Les horaires de ce lot doivent indiquer un décalage explicite. Sans ce décalage, la ligne reçoit un motif de rejet.

---

## Départager les versions d’une livraison

1. Vérifier l’identifiant et l’horodatage d’export.
2. Chercher le dernier export par identifiant. Tracer les versions antérieures avec `version_ancienne`.
3. En cas d’égalité à la date d’export la plus récente, isoler les lignes en `version_ambigue`.
4. Appliquer les autres règles au dernier enregistrement retenu.

Par exemple, entre un export à 8 h et un export à 9 h pour un même identifiant, la version de 9 h est candidate aux contrôles. Avec deux exports au dernier instant, on conserve la trace des deux lignes dans les rejets.

---

## Exercice — Prévoir le résultat de la préparation

[Énoncé de l’exercice](../../sandbox/exercices/03_preparer_donnees/04_fuseaux_versions/README.md)

---

## Contrôler la cardinalité de la jointure

```python
articles = pd.DataFrame({"article_id": ["A01", "A02"]})
poids = pd.DataFrame({"article_id": ["A01"], "poids_kg": [2]})
articles_enrichis = articles.merge(
    poids, how="left", on="article_id", validate="many_to_one"
)
display(articles_enrichis)
```

La jointure gauche conserve `A02` avec un poids manquant. `validate="many_to_one"` exige un identifiant unique à droite et autorise plusieurs lignes portant cet identifiant à gauche. Dans le TP, le dispatch joue le rôle de la table de gauche et les mesures GPS celui de la table de droite.

Après la sélection des versions et la validation métier, il doit rester une seule ligne par `livraison_id` dans le lot préparé. Vérifier aussi les codes `chauffeur_id`, `vehicule_id` et `zone_id` dans les référentiels.

---

## Vérifier le volume après enrichissement

Comparez les effectifs avant et après l’ajout des traces. Une ligne en moins peut signaler une jointure interne qui a retiré une livraison sans trajet. Une ligne en plus peut signaler plusieurs correspondances pour le même identifiant.

Vérifiez aussi les valeurs ajoutées. Pour une livraison sans correspondance GPS, la jointure doit conserver la ligne avec une distance inconnue.

---

## Exercice — Corriger une jointure qui perd des livraisons

[Énoncé de l’exercice](../../sandbox/exercices/03_preparer_donnees/05_jointure/README.md)

---

## Écrire le lot dans une transaction

```python
from sqlalchemy import Date, Numeric

types_sql = {
    "cout_chf": Numeric(9, 2), "retard_minutes": Numeric(12, 2),
    "jour_promis_local": Date(), "jour_livre_local": Date(),
}

with engine.begin() as connexion:
    connexion.exec_driver_sql(
        "TRUNCATE staging.livraisons_preparees, staging.rejets_livraisons"
    )
    preparees.to_sql("livraisons_preparees", connexion,
                     schema="staging", if_exists="append", index=False, dtype=types_sql)
    rejets.to_sql("rejets_livraisons", connexion,
                  schema="staging", if_exists="append", index=False)
```

Le TP traite le fichier comme un lot complet. La transaction remplace ensemble les lignes préparées et les rejets du lot précédent. Si une insertion échoue, PostgreSQL annule aussi le remplacement. `dtype` associe explicitement les décimaux et les jours à leurs types PostgreSQL. `index=False` écrit les colonnes du lot sans ajouter l’index pandas.

Appliquez cette écriture aux DataFrames `preparees` et `rejets` construits dans votre notebook. Les tables de destination sont créées par l’initialisation de PostgreSQL.

---

## Vérifier le résultat du traitement

Une fois le lot chargé depuis votre notebook, exécutez cette requête dans la console PostgreSQL.

```sql
SELECT count(*) FILTER (WHERE statut = 'LIVREE') AS effectuees,
       count(*) FILTER (WHERE ponctuelle) AS ponctuelles,
       count(distance_m) FILTER (WHERE statut = 'LIVREE') AS distances_connues,
       sum(cout_chf) FILTER (WHERE statut = 'LIVREE') AS cout_total_chf
FROM staging.livraisons_preparees;
```

Comptez aussi les lignes des deux tables de `staging`. Leur somme doit retrouver le volume lu dans le CSV. Le lot préparé doit contenir au plus une ligne par livraison. Une relance sur le même fichier doit reproduire ces contrôles.

---

## Exercice — Auditer le lot préparé

[Énoncé de l’exercice](../../sandbox/exercices/03_preparer_donnees/06_audit/README.md)

---

## Projet fil rouge — Livrer un lot vérifiable

**Livrables** — Une table de livraisons préparées, un registre de rejets avec numéro de ligne et motif, et une requête qui rapproche les volumes et les coûts avec le lot de départ.

**Validation** — L’identité de chaque livraison est stable. Les horaires se comparent en UTC et les jours métier se lisent à Genève. Les absences de distance restent visibles. Les deux tables `staging` correspondent au même lot à chaque relance.

---

## Contrôler le lot avant le chargement de l’entrepôt

- **Profilage** — Observer les types, unités, valeurs absentes et doublons avant de transformer.
- **Règle de qualité** — Décider quoi conserver, corriger ou envoyer en rejet, puis tracer cette décision.
- **Transaction** — Rassembler les écritures qui doivent aboutir ensemble.
- **Cas d’usage** — Un transporteur rapproche ses exports de dispatch et ses GPS pour rendre la comparaison des tournées reproductible.

Le modèle fixe ce qu’une livraison valide doit contenir. Le traitement prépare les valeurs et documente les écarts. Les contrôles de volume, d’unicité, de fuseau horaire et de couverture rendent le lot vérifiable avant le chargement de l’entrepôt.

<details><summary>Erreurs fréquentes</summary>

- Comparer directement les chaînes `09:30+01:00` et `08:40Z`.
- Choisir arbitrairement la première occurrence d’un identifiant dans le CSV.
- Utiliser une jointure interne pour enrichir avec une distance facultative.
- Mélanger une colonne d’index pandas avec les champs attendus par la table.
- Charger les livraisons et les rejets dans deux transactions indépendantes.

</details>

<details><summary>Questions de révision</summary>

1. À quoi sert la zone `staging` ?
2. Quel lien unit SQLAlchemy et Psycopg ?
3. Pourquoi convertir les horaires en UTC avant de les soustraire ?
4. Que vérifie `validate="many_to_one"` ?
5. Comment démontrer que la relance ne duplique pas le lot ?

</details>

---

## Exercice — Contrôler le bilan sur le lot complet

[Énoncé de l’exercice](../../sandbox/exercices/03_preparer_donnees/07_bilan_complet/README.md)

---

## QCM — Profilage

Que cherche-t-on pendant le profilage, avant de transformer un lot ?

- **A.** Les couleurs et le format du tableau de bord.
- **B.** Le total publié après application des règles métier.
- **C.** La structure des données, les absences, les valeurs atypiques et les clés répétées.

<details><summary>Réponse expliquée</summary>

**C.** Le profilage décrit les données reçues. Il aide à choisir les conversions et les contrôles à appliquer.

</details>

---

## QCM — Zone de préparation

Quel rôle joue une zone de staging dans le traitement d’un lot ?

- **A.** Présenter les indicateurs finaux aux responsables.
- **B.** Préparer les formats et tracer les contrôles avant le chargement analytique.
- **C.** Enregistrer les opérations dans le logiciel source.

<details><summary>Réponse expliquée</summary>

**B.** Le staging accueille les données en cours de préparation, ainsi que les décisions sur les anomalies détectées.

</details>

---

## QCM — Codes lus en texte

Pourquoi lire un code comme `0042` avec un type texte lors de l’import initial d’un CSV ?

- **A.** Pour calculer la moyenne des codes comme des nombres.
- **B.** Pour remplacer automatiquement les codes en double.
- **C.** Pour conserver ses caractères, y compris les zéros en tête.

<details><summary>Réponse expliquée</summary>

**C.** Un identifiant désigne un objet. Une conversion en nombre peut en modifier la représentation et gêner le rapprochement avec le référentiel.

</details>

---

## QCM — Normaliser une clé

Une règle ignore les espaces en bordure et la casse d’un code. Quelle valeur obtient-on à partir de ` ab007 ` après `strip` et `upper` ?

- **A.** `AB007`
- **B.** `ab007`
- **C.** `AB7`

<details><summary>Réponse expliquée</summary>

**A.** `strip` retire les espaces externes et `upper` met les lettres en majuscules. Le reste du code est conservé.

</details>

---

## QCM — Valeur inconnue

Une mesure facultative manque mais toutes les autres règles sont satisfaites. Comment garder l’observation utilisable et l’absence visible ?

- **A.** Conserver la ligne et remplacer la mesure par zéro.
- **B.** Conserver la ligne et laisser la mesure à `NULL`.
- **C.** Écarter la ligne entière dès qu’une mesure facultative manque.

<details><summary>Réponse expliquée</summary>

**B.** La ligne reste disponible pour les autres analyses. La valeur `NULL` permet de mesurer la couverture des observations.

</details>

---

## QCM — Motif de rejet

Que doit contenir un rejet pour que l’équipe puisse vérifier la ligne dans son export d’origine ?

- **A.** Le nombre total de rejets et la moyenne du lot.
- **B.** Le nouveau total après suppression des anomalies.
- **C.** Une référence à la ligne source et le motif du rejet.

<details><summary>Réponse expliquée</summary>

**C.** La référence permet de retrouver la valeur reçue. Le motif indique quelle règle a conduit à écarter la ligne.

</details>

---

## QCM — Accès à PostgreSQL

Quel rôle joue Psycopg lorsqu’une application crée une connexion PostgreSQL avec SQLAlchemy ?

- **A.** Psycopg choisit les règles métier que pandas doit appliquer.
- **B.** Psycopg transforme les lignes du résultat en graphiques.
- **C.** Psycopg est le pilote utilisé pour communiquer avec PostgreSQL.

<details><summary>Réponse expliquée</summary>

**C.** SQLAlchemy fournit l’interface de connexion. Psycopg prend en charge les échanges avec PostgreSQL.

</details>

---

## QCM — Comparer des horaires

Deux horodatages portent des décalages différents. Quelle préparation permet de calculer correctement leur écart ?

- **A.** Comparer les heures affichées après avoir supprimé les décalages.
- **B.** Transformer d’abord les deux horaires en dates sans heure.
- **C.** Convertir les deux instants sur la même échelle, par exemple en UTC.

<details><summary>Réponse expliquée</summary>

**C.** La conversion vers une échelle commune tient compte du décalage d’origine et conserve l’instant représenté.

</details>

---

## QCM — Jour métier

Des événements sont stockés en UTC. Comment les regrouper selon le jour civil d’une équipe située dans un autre fuseau ?

- **A.** Convertir les horaires vers le fuseau métier avant d’en extraire la date.
- **B.** Extraire d’abord la date UTC et lui associer ensuite le nom du fuseau.
- **C.** Regrouper d’après l’heure à laquelle le fichier a été chargé.

<details><summary>Réponse expliquée</summary>

**A.** Un même instant peut tomber sur deux dates différentes selon le fuseau. Le jour métier se lit après conversion.

</details>

---

## QCM — Version récente

Selon une règle qui retient la dernière version, comment choisir entre deux exports d’un même événement horodatés à des instants distincts ?

- **A.** Retenir la ligne qui apparaît en premier dans le fichier.
- **B.** Comparer leurs instants d’export et prendre le plus récent.
- **C.** Retenir la ligne qui contient la mesure la plus élevée.

<details><summary>Réponse expliquée</summary>

**B.** L’horodatage d’export sert à établir l’ordre des versions d’un même événement.

</details>

---

## QCM — Versions à départager

Deux versions différentes d’un événement partagent l’instant d’export le plus récent. La règle n’a pas de critère supplémentaire. Que faire ?

- **A.** Retenir la première ligne dans l’ordre du fichier.
- **B.** Isoler les deux lignes pour examen et conserver leur motif.
- **C.** Fabriquer une version en prenant la moyenne de leurs mesures.

<details><summary>Réponse expliquée</summary>

**B.** L’horodatage ne permet pas de départager ces versions. L’examen doit pouvoir s’appuyer sur les deux lignes d’origine.

</details>

---

## QCM — Enrichissement facultatif

On veut ajouter des coordonnées à des adresses en conservant toutes les adresses. Quelle jointure utiliser quand les adresses sont à gauche ?

- **A.** Une jointure gauche.
- **B.** Une jointure interne.
- **C.** Une jointure droite qui conserve les coordonnées.

<details><summary>Réponse expliquée</summary>

**A.** La jointure gauche garde les adresses et laisse à `NULL` les colonnes de coordonnées absentes.

</details>

---

## QCM — Contrôle many-to-one

Que vérifie `validate="many_to_one"` lorsque pandas joint plusieurs observations à un référentiel placé à droite ?

- **A.** La clé doit être unique seulement dans les observations à gauche.
- **B.** La clé de jointure est unique dans le référentiel.
- **C.** Chaque observation provenant de gauche possède une correspondance.

<details><summary>Réponse expliquée</summary>

**B.** La validation porte sur la cardinalité. Elle évite qu’une clé répétée à droite multiplie les observations.

</details>

---

## QCM — Écriture du lot

Pourquoi écrire les lignes préparées et les rejets du même lot dans une transaction commune ?

- **A.** Pour que les deux résultats soient validés ou annulés ensemble.
- **B.** Pour réécrire les lignes du fichier reçu avant son archivage.
- **C.** Pour créer automatiquement un index pour chaque colonne.

<details><summary>Réponse expliquée</summary>

**A.** Un échec peut annuler les deux écritures. Les tables continuent ainsi de représenter le même lot.

</details>

---

## QCM — Bilan des volumes

Un lot attribue à chaque ligne source une seule issue, « retenue » ou « rejetée ». Quel contrôle permet de rapprocher les volumes ?

- **A.** Additionner le nombre de lignes retenues et de lignes rejetées, puis comparer au volume reçu.
- **B.** Comparer le nombre de lignes retenues au nombre de colonnes du fichier.
- **C.** Comparer uniquement les totaux de mesures des lignes retenues.

<details><summary>Réponse expliquée</summary>

**A.** Les deux issues couvrent ensemble le lot. Un écart de volume révèle une ligne perdue ou comptée plusieurs fois.

</details>
