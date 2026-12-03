# Exercice 09 — Quelle tournée examiner demain ?

`09_route_mart/task.sql` · `python run.py 09`

Construisez `mart.routes` au grain d’une tournée. Parmi les livraisons effectuées, exposez `route_id`, le nombre d’évaluables `n`, les ponctuelles `ok`, le taux `rate_pct` et le coût total `cost_chf`.

Classez les taux croissants. Donnez votre priorité avec deux chiffres et une réserve sur la taille des groupes. Recalculez le taux global à partir de `n` et `ok`.

**À rendre.** Le classement des tournées, le taux global et une réserve sur la décision.

<details><summary>Deux indices si besoin</summary>

1. `count(on_time)` compte les valeurs vraies et fausses.
2. Conservez les deux effectifs et arrondissez le pourcentage seulement à l’affichage.

</details>
