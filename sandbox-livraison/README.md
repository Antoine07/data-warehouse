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

Le bilan est établi au **10 décembre 2026 à 12 h, heure de Genève**. La constante `OBSERVED_AT` fixe cet instant dans le script fourni. Les résultats doivent rester comparables quand vous rejouez le lot.

---

## Démarrer et comprendre les sources

Le dossier `sandbox-livraison` contient le `compose.yaml` du TP, les sources dans `data` et le serveur Node.js dans `api`. Depuis la racine du dépôt, ouvrez ce dossier et lancez son JupyterLab, son PostgreSQL et l’API.

```bash
cd sandbox-livraison
docker compose --profile api up -d --build --wait
```

Ouvrez JupyterLab à l’adresse `http://127.0.0.1:8886/lab`. L’atelier utilise les dépendances Python du cours, dont SQLAlchemy, psycopg, pandas, DuckDB, Matplotlib et Pytest. La base du TP est publiée sur le port local `5441` et `DATABASE_URL` la rend accessible depuis JupyterLab. Le dossier `sandbox-livraison` y est monté sous `/atelier`.

```bash
cd /atelier
python extraire_api.py
python pipeline.py
python -m pytest -q
```

| Source | Grain | Colonnes utiles |
| --- | --- | --- |
| `data/livraisons.csv` | Une ligne par colis prévu, avant dédoublonnage. Environ 80 000 lignes. | `livraison_id`, `client_id`, `zone_id`, `tournee_id`, `expedie_le`, `promis_le`, `cout_chf`, `distance_km`. Le coût et la distance sont imputés à ce colis. |
| `data/suivi_colis.csv` | Un scan par ligne, avant dédoublonnage. Environ 240 000 lignes. | `evenement_id`, `livraison_id`, `horodatage`, `statut`. Un colis peut avoir plusieurs scans. |
| API `GET /zones` | Une zone de livraison. | `zone_id`, `commune`. |
| API `GET /tournees` | Un circuit réutilisé d’un jour à l’autre. | `tournee_id`, `depot`, `vehicule`. |

Le script `extraire_api.py` enregistre les réponses JSON brutes dans `data/extraits`. Le script `pipeline.py` ouvre les deux CSV et les deux extraits dans DuckDB et vérifie l’accès à PostgreSQL. Le test fourni contrôle qu’une valeur illisible reste visible à la lecture.

---

## Exercice 1 — Explorer les trois sources

Ajoutez vos requêtes dans `pipeline.py` à l’intérieur du bloc qui ouvre DuckDB. Relancez le script pour afficher les résultats.

1. **Récupérez les référentiels.** Interrogez l’API avec le script fourni. Vous pouvez aussi suivre l’encadré « Continuer avec les fichiers fournis ». Ouvrez les deux fichiers JSON dans `data/extraits` et repérez la clé qui permet de relier chacun d’eux au registre des livraisons.
2. **Profilez les deux CSV dans DuckDB.** Pour `livraisons_raw` et `suivi_raw`, comptez les lignes et les identifiants distincts. Trouvez un identifiant répété dans chaque source, puis affichez toutes ses lignes pour distinguer copie exacte et versions différentes.
3. **Vérifiez les clés de jointure.** Contrôlez l’unicité des identifiants dans les référentiels. Cherchez des livraisons dont la zone ou la tournée est absente du référentiel, ainsi que des scans sans livraison correspondante.

**À produire.** Un petit bilan des quatre entrées avec le grain, la clé, le nombre de lignes et un exemple d’anomalie observée dans chaque CSV.

<details><summary>Voir le script Python fourni pour interroger l’API</summary>

[Script Python](extraire_api.py)

Vous pouvez aussi exécuter ce code dans une cellule JupyterLab. Le chemin `/atelier/data/extraits` désigne le dossier de sortie dans les deux cas. `urlopen` effectue une requête HTTP avec un délai maximal. Le script lit les deux réponses avant de les enregistrer. L’adresse `api-geneve` correspond au nom du service Docker accessible depuis JupyterLab.

</details>

<details><summary>Continuer avec les fichiers fournis</summary>

Les fichiers `data/zones.json` et `data/tournees.json` contiennent les mêmes référentiels que l’API. Depuis la racine du dépôt, entrez dans `sandbox-livraison` et démarrez JupyterLab et PostgreSQL.

```bash
cd sandbox-livraison
docker compose up -d --build --wait
```

Ouvrez `http://127.0.0.1:8886/lab`, puis lancez ces commandes dans le terminal de JupyterLab.

```bash
cd /atelier
mkdir -p data/extraits
cp data/zones.json data/tournees.json data/extraits/
python pipeline.py
python -m pytest -q
```

Les deux méthodes déposent les référentiels dans `data/extraits`. Vous pouvez poursuivre avec les mêmes requêtes et les mêmes tests.

</details>

---

## Exercice 2 — Nettoyer et documenter les rejets

1. **Dédoublonnez.** Pour chaque CSV, retirez les copies exactes et comptez les copies retirées. Si plusieurs versions restent pour le même identifiant (`livraison_id` ou `evenement_id`), écartez toutes ces versions et indiquez le motif.
2. **Validez les livraisons.** Les quatre identifiants doivent être renseignés après suppression des espaces. La zone et la tournée doivent figurer dans leurs référentiels. Le coût et la distance doivent être lisibles et positifs ou nuls. Les deux dates doivent être lisibles, et l’expédition doit précéder ou coïncider avec la promesse et avec l’instant du bilan.
3. **Validez les scans.** Un scan doit avoir un identifiant et concerner une livraison valide. Son horodatage doit être compris entre l’expédition et l’instant du bilan, bornes incluses. Les statuts admis sont `PRIS_EN_CHARGE`, `EN_TOURNEE`, `TENTATIVE`, `LIVRE` et `ANNULE`.
4. **Rendez le tri vérifiable.** Créez `livraisons_valides`, `suivi_valide`, `livraisons_rejetees` et `evenements_rejetes`. Pour chaque rejet, conservez la ligne brute, `lot_id` et un motif. Si plusieurs règles échouent, retenez le premier motif selon un ordre que vous expliquez.

**Contrôle.** Pour chaque CSV, le nombre de lignes brutes doit être égal au nombre de lignes valides plus les lignes rejetées et les copies exactes retirées. Comptez les rejets par motif.

<details><summary>Indice sur les valeurs et les jointures</summary>

`TRIM` et `NULLIF` aident à repérer les champs vides. `TRY_CAST` permet de séparer les valeurs numériques ou temporelles illisibles. Gardez les colonnes d’origine pour expliquer une conversion qui échoue. Une jointure externe avec le référentiel permet de retrouver les codes inconnus.

</details>

---

## Exercice 3 — Reconstruire le suivi et le tester

1. **Réduisez les scans avant la jointure.** Gardez le dernier scan valide de chaque livraison à l’instant du bilan. Classez les scans de la date la plus récente à la plus ancienne et, à date égale, de l’identifiant le plus grand au plus petit. Rapprochez le résultat des livraisons valides en conservant toutes les livraisons.
2. **Calculez l’état à l’instant du bilan.** Sans scan valide, affectez `SANS_SUIVI`. Avec un dernier scan `LIVRE`, renseignez `livre_le` avec son horodatage. Pour les autres statuts, laissez `livre_le` vide. Un colis livré au plus tard à l’heure promise est ponctuel. Pour un colis livré, le retard est le dépassement de l’heure promise en minutes, avec zéro si la livraison est ponctuelle.
3. **Ajoutez des tests Pytest en mémoire.** Préparez de petits jeux de données dans `test_pipeline.py`. Appelez les fonctions ou les requêtes que votre ETL utilise et écrivez les assertions selon Arrange, Act, Assert.

| Cas à tester | Comportement attendu |
| --- | --- |
| Un coût illisible ou une zone inconnue | La livraison est rejetée avec le bon motif. |
| Une copie exacte et un identifiant avec deux versions | La copie compte une fois, les versions contradictoires sont écartées. |
| Deux scans pour un colis et aucun scan pour un autre | Une ligne de suivi par colis. Le dernier scan l’emporte et le colis sans scan reste présent. |
| Un scan antérieur à l’expédition et un colis livré exactement à l’heure promise | Le scan incohérent est rejeté et la livraison à l’heure est ponctuelle. |

**Contrôle.** La table préparée doit avoir autant de lignes que `livraisons_valides`. Aucun `livraison_id` ne doit s’y répéter.

<details><summary>Indice sur le dernier scan</summary>

`ROW_NUMBER()` donne un rang à chaque scan dans une partition par `livraison_id`. Identifiez le rang qui correspond au dernier scan après avoir défini l’ordre. Comparez les nombres de lignes avant et après la jointure.

</details>

---

## Exercice 4 — Charger l’entrepôt en étoile

Le grain de `fact_livraisons` est **une ligne par livraison de colis**. Complétez cette étoile avec les clés primaires et étrangères, les mesures et la provenance des champs de chaque table.

<figure class="course-diagram prep-flow geneve-star" aria-label="fact_livraisons au centre, reliée à dim_date, dim_zone, dim_tournee et dim_client">
  <div class="prep-output geneve-fait"><strong>fact_livraisons</strong><span>Une livraison de colis</span></div>
  <div class="prep-output geneve-date"><strong>dim_date</strong><span>Jour promis à Genève</span></div>
  <div class="prep-output geneve-zone"><strong>dim_zone</strong><span>Commune</span></div>
  <div class="prep-output geneve-tournee"><strong>dim_tournee</strong><span>Dépôt et véhicule</span></div>
  <div class="prep-output geneve-client"><strong>dim_client</strong><span>Compte client</span></div>
  <span class="geneve-lien-date" aria-hidden="true">↓</span>
  <span class="geneve-lien-zone" aria-hidden="true">→</span>
  <span class="geneve-lien-tournee" aria-hidden="true">←</span>
  <span class="geneve-lien-client" aria-hidden="true">↑</span>
</figure>

1. **Créez le schéma `dw_geneve` dans PostgreSQL.** Alimentez `dim_zone` et `dim_tournee` avec les deux référentiels, `dim_client` avec les clients valides et `dim_date` avec le jour promis dans le fuseau `Europe/Zurich`. Gardez les heures d’origine en `TIMESTAMPTZ` et les montants en `NUMERIC`.
2. **Chargez les dimensions puis les faits.** La clé du fait est `livraison_id`. Ajoutez les quatre clés étrangères, les heures, le statut, le dernier scan, le coût CHF, la distance km, la ponctualité et le retard. Conservez `lot_id` dans les faits et chargez les deux tables de rejet dans le même schéma.
3. **Rendez le chargement relançable.** Rejouez le même instantané dans une seule transaction. Si vous videz les tables du TP, commencez par les faits, puis les dimensions. Rechargez ensuite les dimensions avant les faits. Utilisez `connect_postgres()` pour ouvrir la connexion.

**Contrôle.** Relancez le chargement deux fois. Vérifiez le nombre de faits, l’absence de clés orphelines et le total des coûts. Ils doivent être identiques après les deux chargements, pour le même lot.

<details><summary>Indice sur la transaction</summary>

Avec SQLAlchemy, `with moteur.begin() as connexion` valide les opérations ensemble si le bloc réussit. En cas d’erreur, la transaction est annulée. Avec `to_sql`, ajoutez les lignes aux tables existantes avec `if_exists="append"` afin de conserver les contraintes définies en SQL.

Dans PostgreSQL, `(promis_le AT TIME ZONE 'Europe/Zurich')::date` donne la date de la promesse à Genève à partir d’une colonne `TIMESTAMPTZ`.

</details>

---

## Exercice 5 — Produire trois data marts

Créez ces tables dans le schéma `mart_geneve` à partir de `dw_geneve`. Chaque table doit répondre à la question d’une équipe.

| Table | Grain | Colonnes et règles attendues |
| --- | --- | --- |
| `mart_ponctualite` | Jour promis × zone × tournée | Nombre total de livraisons, nombre de colis livrés, nombre de colis ponctuels, taux de ponctualité et retard moyen des colis livrés en retard. Le taux est le nombre de colis ponctuels divisé par le nombre de colis livrés. Laissez le taux vide si aucun colis n’est livré. |
| `mart_couts` | Mois promis × zone | Pour les colis livrés, comptez les colis et calculez le coût total et le coût moyen en CHF. Calculez l’écart-type échantillonnal des coûts et le coefficient de variation. Laissez le CV vide si le groupe compte moins de deux colis ou si son coût moyen est nul. |
| `mart_suivi_client` | Un colis en cours après l’heure promise | Retenez `PRIS_EN_CHARGE`, `EN_TOURNEE` et `TENTATIVE` si l’heure promise est strictement passée. Affichez le client, le colis, la zone, la tournée, le dernier scan, l’heure promise et le dépassement en minutes. Triez votre liste de contact du plus grand dépassement au plus petit. |

1. **Exploitation.** Choisissez une tournée à examiner sur une période que vous précisez. Justifiez votre choix avec le volume livré et le taux de ponctualité. Pour agréger plusieurs jours, additionnez les volumes avant de recalculer le taux.
2. **Finance.** Choisissez un mois. Classez les zones par coût total décroissant, calculez leur part cumulée et tracez le Pareto. Identifiez les zones nécessaires pour atteindre au moins 80 % du coût.
3. **Service client.** Relevez les trois colis à traiter en priorité à l’instant du bilan. Indiquez quel indicateur détermine cet ordre.

**Contrôles.** Rapprochez les volumes du mart de ponctualité avec les faits et les coûts du mart finance avec les seuls colis livrés. Vérifiez que la liste du service client contient au plus une ligne par colis et qu’elle respecte les critères de statut et de date.

---

## Exercice 6 — Rejouer et présenter le lot dans un notebook

Créez `restitution.ipynb` dans le dossier du TP. Une fois les référentiels dans `data/extraits`, utilisez le notebook pour rejouer le lot et présenter les résultats.

1. **Lancez les tests puis le pipeline.** Exécutez les deux commandes dans la même cellule. Affichez le résultat des tests et arrêtez la cellule dès qu’une commande échoue.
2. **Lisez les résultats dans PostgreSQL.** Affichez le bilan du lot avec les lignes brutes, valides, rejetées et dédoublonnées. Lisez les trois data marts avec pandas et SQLAlchemy.
3. **Présentez les décisions.** Tracez le taux de ponctualité par tournée et le Pareto des coûts pour une période précisée. Affichez les trois colis prioritaires dans un tableau. Justifiez une décision par équipe à partir de ces résultats.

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
