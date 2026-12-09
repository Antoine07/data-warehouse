# Exercice 03 — Pourquoi les deux moyennes divergent-elles ?

`03_weighted_rate/task.sql` · `python run.py 03`

Dans `staging.scored`, créée à l’étape 02, une livraison est évaluable si `delay_min` est renseigné. Un retard nul indique une remise ponctuelle. Pour chaque tournée, affichez le nombre d’évaluables, le nombre de ponctuelles et leur taux en pourcentage.

Comparez la moyenne simple des deux taux au taux global recalculé sur les effectifs. Rendez les deux pourcentages à une décimale et justifiez celui à communiquer. Que renvoyer si personne n’est évaluable ?

**À rendre.** Les effectifs par tournée et les deux pourcentages expliqués.

<details><summary>Deux indices si besoin</summary>

1. `count(delay_min)` ignore les valeurs absentes. `FILTER (WHERE …)` limite un agrégat.
2. Gardez les effectifs dans une vue puis protégez la division avec `NULLIF`.

</details>
