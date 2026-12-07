---
marp: true
html: true
---

# Atomicité · Valider une opération entière

Le sigle **ACID** réunit l’**atomicité**, la **cohérence**, l’**isolation** et la **durabilité**. L’atomicité regroupe plusieurs écritures dans une même opération. Ici, transférer du stock revient à retirer des unités du dépôt A et à ajouter la même quantité au dépôt B.

Ouvrez la console PostgreSQL depuis la racine du dépôt.

```sh
docker compose -f docker/compose.yaml exec postgres psql -U student -d formation
```

<details><summary>Initialiser le stock de l’exercice</summary>

```sql
CREATE SCHEMA IF NOT EXISTS atelier_acid;

CREATE TABLE IF NOT EXISTS atelier_acid.stock (
    depot text PRIMARY KEY,
    quantite integer NOT NULL CHECK (quantite >= 0)
);

INSERT INTO atelier_acid.stock (depot, quantite)
VALUES ('A', 10), ('B', 5)
ON CONFLICT (depot) DO UPDATE SET quantite = EXCLUDED.quantite;
```

</details>

```sql
BEGIN;
UPDATE atelier_acid.stock SET quantite = quantite - 3 WHERE depot = 'A';
UPDATE atelier_acid.stock SET quantite = quantite + 3 WHERE depot = 'B';
COMMIT;
```

`BEGIN` ouvre la transaction. `COMMIT` valide les deux écritures ensemble. A possède 7 unités et B en possède 8. [Transactions dans PostgreSQL](https://www.postgresql.org/docs/17/tutorial-transactions.html)

---

## Cohérence · Faire respecter une règle

La **cohérence** signifie que les données validées respectent les règles du modèle. Par exemple, `CHECK (quantite >= 0)` impose un stock positif ou nul. Exécutez les instructions une à une dans `psql`.

```sql
BEGIN;
UPDATE atelier_acid.stock SET quantite = quantite + 12 WHERE depot = 'B';

-- Ce débit dépasse le stock disponible. Le CHECK provoque une erreur.
UPDATE atelier_acid.stock SET quantite = quantite - 12 WHERE depot = 'A';

ROLLBACK;
SELECT depot, quantite FROM atelier_acid.stock ORDER BY depot;
```

L’erreur met la transaction en échec. `ROLLBACK` annule aussi le crédit passé sur B. Les stocks retrouvent leur état juste avant le `BEGIN`.

---

## Exercice — Vérifier un transfert et son annulation

[Énoncé de l’exercice](../../sandbox/exercices/acid_postgres/01_transfert_stock/README.md)

---

## Isolation · Observer deux sessions

L’**isolation** règle ce qu’une session peut voir pendant qu’une autre modifie les données. Au niveau `READ COMMITTED`, une lecture dans B utilise l’état validé au début de sa requête.

Dans la console A, ajoutez une unité au stock et laissez la transaction ouverte.

```sql
BEGIN;
UPDATE atelier_acid.stock SET quantite = quantite + 1 WHERE depot = 'A';
```

Ouvrez une deuxième console avec la commande du début du chapitre. Exécutez ces requêtes dans la session B.

```sql
BEGIN ISOLATION LEVEL READ COMMITTED;
SELECT quantite FROM atelier_acid.stock WHERE depot = 'A';
```

B lit le stock du dernier état validé. Dans A, exécutez `COMMIT;`. Dans B, relancez le même `SELECT` pour voir la nouvelle quantité, puis terminez par `COMMIT;`. [Isolation READ COMMITTED](https://www.postgresql.org/docs/17/transaction-iso.html#XACT-READ-COMMITTED)

---

## Durabilité · Retrouver un résultat validé

Avec les réglages de l’atelier, un `COMMIT` confirmé rend les écritures **durables**. PostgreSQL utilise un journal appelé **WAL** pour récupérer les écritures validées après une interruption. Le volume Docker conserve les fichiers de la base sur le disque.

Quittez `psql` avec `\q`. Ouvrez une nouvelle connexion à la base `formation`, puis relisez le stock.

```sql
SELECT depot, quantite FROM atelier_acid.stock ORDER BY depot;
```

La nouvelle connexion retrouve les écritures validées. [Journal WAL et reprise](https://www.postgresql.org/docs/17/wal-intro.html)

---

## Exercice — Suivre un transfert depuis deux sessions

[Énoncé de l’exercice](../../sandbox/exercices/acid_postgres/02_deux_sessions/README.md)
