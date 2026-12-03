# 12 exercices de SQL, DuckDB et pytest

Vous travaillez pour un transporteur. Il veut savoir combien de livraisons sont ponctuelles, si les distances observées sont représentatives et si ces chiffres tiennent encore après un nouvel export. Pour chaque exercice, écrivez d’abord le résultat que vous attendez, exécutez votre solution, puis expliquez tout écart.

## Démarrer dans la sandbox

Depuis la racine du dépôt, lancez les services et ouvrez un terminal dans le dossier des exercices.

```sh
docker compose -f sandbox/compose.yaml up --build --wait
docker compose -f sandbox/compose.yaml exec -w /atelier/exercices_duckdb atelier sh
```

Dans ce terminal, écrivez la première requête dans `reponses/01_counts.sql`. Le test d’un fichier encore vide vous indique quelle requête compléter. Vous pouvez éditer les fichiers depuis JupyterLab ou depuis votre éditeur sur le poste. Affichez le résultat, puis lancez le test associé.

```sh
python run_query.py reponses/01_counts.sql
python -m pytest -q test_sql.py -k test_01
```

Chaque lancement ouvre une base DuckDB en mémoire. Chaque test reçoit aussi sa propre base. Remplacez les commentaires dans les neuf fichiers SQL par un `SELECT` chacun. Les tests comparent les colonnes dans l’ordre demandé. Triez les résultats de plusieurs lignes par leur première colonne.

| Table | Données disponibles |
| --- | --- |
| `registre` | L’extrait pédagogique ci-dessous. Les heures concernent un seul jour, en heure locale. `cout` est en CHF. |
| `brut` | Le vrai `data/deliveries.csv`, lu en texte pour conserver les valeurs d’origine. Une même livraison peut apparaître dans plusieurs exports. |
| `traces` | Un échantillon GPS volontairement incomplet pour les exercices 8 et 9. Seules L001 (3 200 m) et L002 (4 700 m) ont une mesure. |

| id | tournee | statut | promise | reelle | cout |
| --- | --- | --- | --- | --- | ---: |
| L001 | T-A | LIVREE | 09:00 | 08:55 | 12,40 |
| L002 | T-A | LIVREE | 09:30 | 09:40 | 15,10 |
| L003 | T-B | LIVREE | 10:00 | 10:00 | 9,50 |
| L004 | T-B | ANNULEE | 11:00 | NULL | 0,00 |

## Compter avant de calculer

### 1. Compter les lignes et les valeurs connues

Dans `01_counts.sql`, renvoyez sur une ligne le nombre de livraisons prévues, puis le nombre d’heures réelles renseignées. Avant d’exécuter, entourez sur votre feuille la ligne qui explique l’écart entre les deux compteurs.

**Contrôle.** Vous devez pouvoir expliquer pourquoi `COUNT(*)` et `COUNT(reelle)` donnent deux réponses différentes.

### 2. Définir la ponctualité au niveau d’une livraison

Dans `02_punctuality.sql`, renvoyez l’identifiant et un booléen par ligne. La promesse est tenue lorsque l’heure réelle est antérieure ou égale à l’heure promise. Si une heure manque, le résultat est inconnu. Prédisez les valeurs de L003 et L004 avant de lancer le test.

**Indice.** Essayez directement une comparaison entre les deux colonnes.

### 3. Comparer les coûts et les effectifs par tournée

Dans `03_routes.sql`, gardez les livraisons effectuées. Pour chaque tournée, renvoyez son code, le nombre de livraisons dont les deux heures sont connues, le nombre de ponctuelles et le coût total. Calculez la ligne T-A à la main.

**Contrôle.** Le total de T-A vaut 27,50 CHF. Un `COUNT` appliqué à un booléen compte aussi les valeurs fausses. Comment compter seulement les ponctuelles ?

### 4. Reconstituer le taux global

Dans `04_overall_rate.sql`, renvoyez le pourcentage global de livraisons ponctuelles parmi les livraisons effectuées évaluables. Arrondissez à une décimale. Prévoyez le cas où aucune livraison n’est évaluable, pour lequel le taux vaut `NULL`.

**À discuter.** Les taux des deux tournées sont 50 % et 100 %. Expliquez à un collègue pourquoi le taux global de l’extrait est 66,7 %.

## Lire un export et contrôler sa qualité

### 5. Retrouver les doublons masqués par le format des codes

Dans `05_duplicates.sql`, interrogez `brut`. Regroupez d’abord par `livraison_id` tel quel. Recommencez en supprimant les espaces extérieurs et en uniformisant la casse. Gardez uniquement les identifiants présents plusieurs fois. Renvoyez l’identifiant normalisé et le nombre d’occurrences.

**Indice.** Utilisez `HAVING` pour filtrer un résultat de groupe. Quel doublon échappait au premier essai ?

### 6. Distinguer coût invalide et coût nul

Dans `06_costs.sql`, convertissez les valeurs de `cout_chf` du CSV en `DECIMAL(9,2)`. Les deux séparateurs décimaux du fichier sont acceptés. Une chaîne illisible donne `NULL`. Sur les 15 lignes brutes, renvoyez trois compteurs dans cet ordre : montants lisibles, montants illisibles, montants exactement égaux à zéro.

**Contrôle.** Les deux premiers compteurs doivent totaliser 15. Repérez la valeur illisible et expliquez ce qu’on perdrait en la remplaçant par zéro.

### 7. Choisir la dernière version et signaler les égalités

Dans `07_versions.sql`, étudiez seulement L002 et L011 dans `brut`. Normalisez les identifiants. Pour chaque identifiant, gardez **toutes** les lignes à la date d’export la plus récente. Renvoyez l’identifiant, le nombre de candidates et l’heure de remise de la candidate unique. Si deux candidates subsistent, renvoyez `NULL` pour la remise.

**Indice.** Comparez les instants en `TIMESTAMPTZ`. Pour le résultat, exprimez la remise en heure UTC dans un `TIMESTAMP` sans fuseau. L’export de L002 à 11 h locales retient une remise à 08 h 40 UTC. Pour L011, que masquerait un `LIMIT 1` ?

### 8. Joindre des traces sans perdre de livraison

Dans `08_gps_readings.sql`, partez des livraisons effectuées de `registre` et ajoutez leur mesure dans `traces`. Renvoyez l’identifiant et la distance en mètres. Faites un premier essai avec `INNER JOIN`, notez l’identifiant disparu, puis corrigez votre jointure.

**Contrôle.** Trois livraisons doivent rester visibles. Une mesure absente reste `NULL`.

### 9. Mesurer la couverture GPS avant de comparer les distances

Dans `09_coverage.sql`, renvoyez, par tournée, son code, le nombre de livraisons effectuées, le nombre de distances mesurées, le pourcentage de couverture puis la distance moyenne observée en mètres. Utilisez l’échantillon GPS de l’exercice 8.

**À discuter.** T-B a une livraison effectuée et aucune trace. Quelles valeurs donner respectivement à sa couverture et à sa distance moyenne ? Expliquez pourquoi ces deux colonnes appellent des réponses différentes.

## Écrire ses propres tests

Écrivez les tests suivants dans `reponses/test_practice.py`. Les fixtures `db` et `query` sont fournies. Par exemple, `db.execute(query("02_punctuality.sql")).fetchall()` exécute votre propre fichier SQL. Organisez chaque test en trois temps : préparer des données, exécuter le code à tester, comparer le résultat à une valeur attendue calculée indépendamment.

Voici le début d’un cas de test. La connexion DuckDB accepte une liste de valeurs pour les paramètres `?`. Utilisez `None` en Python pour insérer un `NULL` en SQL.

```python
def test_on_time_arrival(db, query):
    db.execute("DELETE FROM registre")
    db.execute(
        "INSERT INTO registre VALUES ('X', 'T', 'LIVREE', '09:00', ?, 1.00)",
        ["09:00"],
    )
    rows = db.execute(query("02_punctuality.sql")).fetchall()
    assert rows == [("X", True)]
```

### 10. Faire échouer le test sur une erreur de frontière

Écrivez un test avec `@pytest.mark.parametrize`. Pour chaque cas, videz `registre` dans la base du test et insérez une livraison promise à 09:00. Essayez successivement 08:59, 09:00, 09:01 et une heure réelle absente. Exécutez la requête de l’exercice 2. Associez manuellement chaque heure à la valeur attendue.

**Manipulation.** Dans votre SQL, remplacez provisoirement `<=` par `<`. Identifiez le seul cas qui doit échouer, puis rétablissez la bonne règle.

### 11. Tester un dénominateur vide et des volumes inégaux

Écrivez deux tests indépendants de votre requête de l’exercice 4. Dans le premier, retirez les livraisons effectuées et gardez l’annulation. Le taux attendu est inconnu. Dans le second, ajoutez deux livraisons ponctuelles à T-B. Écrivez le résultat attendu en comptant les livraisons sur papier.

**Contrôle.** La seconde base comporte cinq livraisons évaluables, dont quatre ponctuelles. Votre test doit détecter une implémentation qui renverrait la moyenne simple des pourcentages des tournées.

### 12. Vérifier un aller-retour Parquet et une relance

Dans un test utilisant `tmp_path`, exportez `registre` vers `register.parquet` avec DuckDB. Relisez le fichier avec PyArrow et vérifiez le nombre de lignes, le nombre d’heures réelles absentes et la conservation des deux décimales du coût. Avec DuckDB, recomptez les identifiants distincts du fichier et additionnez les coûts. Répétez l’export vers le même chemin et contrôlez à nouveau le résultat.

**Critères.** Les deux passages produisent quatre identifiants distincts, une heure réelle absente et 37,00 CHF. Utilisez un paramètre pour passer le chemin à `read_parquet(?)`. Le test doit aussi fonctionner dans un répertoire temporaire différent.

## Vérifier son travail

Depuis le terminal des exercices, lancez les neuf contrôles fournis et les tests que vous avez écrits.

```sh
python -m pytest -q test_sql.py reponses/
```

Pour consulter une solution, ouvrez le fichier de même numéro dans `corriges/`. Les exemples des exercices 10 à 12 sont dans `corriges/test_practice_solutions.py`. Pour vérifier l’ensemble du corrigé :

```sh
python -m pytest -q --corriges test_sql.py corriges/
```
