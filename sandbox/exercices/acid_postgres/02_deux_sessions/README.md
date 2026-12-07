# Exercice — Suivre un transfert depuis deux sessions

Réinitialisez le stock avec la première slide. Ouvrez deux consoles `psql` sur la base `formation`.

1. Dans A, transférez 2 unités du dépôt A vers le dépôt B. Laissez la transaction ouverte.
2. Dans B, commencez une transaction en `READ COMMITTED` et affichez les deux stocks. Validez le transfert dans A, puis relancez la lecture dans B.
3. Terminez la transaction de B. Fermez puis rouvrez la console et relisez les stocks.

**À rendre.** Les trois lectures et une explication de ce que chacune permet d’observer sur l’isolation ou la persistance.
