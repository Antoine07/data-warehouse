# Exercice — Vérifier un transfert et son annulation

Réinitialisez le stock avec la première slide. Le dépôt A contient 10 unités et B en contient 5.

1. Transférez 4 unités de A vers B dans une transaction. Validez puis affichez les deux stocks.
2. Tentez ensuite de transférer 20 unités de A vers B. Commencez par créditer B pour observer ce que devient cette écriture lorsque le débit échoue. Exécutez les requêtes une à une, puis saisissez `ROLLBACK;`.
3. Relisez les deux stocks et comparez la somme des quantités avant le premier transfert, après la validation et après l’annulation.

**À rendre.** Les trois relevés de stock et une phrase qui explique la contrainte déclenchée et l’effet du `ROLLBACK`.
