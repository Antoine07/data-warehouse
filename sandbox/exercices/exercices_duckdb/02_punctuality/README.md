# Définir la ponctualité au niveau d’une livraison

Dans `query.sql`, renvoyez l’identifiant et un booléen par ligne. La promesse est tenue lorsque l’heure réelle est antérieure ou égale à l’heure promise. Si une heure manque, le résultat est inconnu. Prédisez les valeurs de L003 et L004 avant de lancer le test.

**Indice.** Essayez directement une comparaison entre les deux colonnes.

Depuis `/atelier/exercices/exercices_duckdb`, lancez `python run_query.py 02_punctuality/query.sql`.
