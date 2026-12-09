# Exercice — Suivre un transfert depuis deux sessions

Réinitialisez le stock avec le bloc « Initialiser le stock » de la première slide. Ouvrez deux consoles `psql` sur la base `formation`. La console 1 réalise les écritures. La console 2 observe le stock.

1. Dans la console 1, démarrez une transaction et transférez 2 unités du dépôt A vers le dépôt B. Laissez cette transaction ouverte.
2. Dans la console 2, démarrez une transaction en `READ COMMITTED` et affichez les deux stocks. Validez ensuite le transfert dans la console 1. En restant dans la transaction de la console 2, relancez le même `SELECT`.
3. Terminez la transaction de la console 2. Fermez-la, ouvrez une nouvelle console sur `formation` et relisez les stocks.

**À rendre.** Les trois lectures et une explication de ce que chacune permet d’observer sur l’isolation ou la persistance.
