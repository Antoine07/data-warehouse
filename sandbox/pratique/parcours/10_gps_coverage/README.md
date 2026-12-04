# Exercice 10 — Combien coûte un kilomètre observé ?

`10_gps_coverage/task.sql` · `python run.py 10`

Un collègue divise tous les coûts par les seuls kilomètres connus. Repérez le biais sur T-B. Dans `mart.gps`, calculez par tournée la couverture GPS des livraisons effectuées et le coût par kilomètre sur les seules distances strictement positives.

Une distance égale à zéro compte comme connue pour la couverture. Affichez `NULL` si aucun kilomètre n’est exploitable. Rendez les deux mesures avec leurs unités et justifiez le périmètre du numérateur.

**À rendre.** Les deux mesures par tournée et le calcul détaillé pour T-B.

<details><summary>Deux indices si besoin</summary>

1. Comptez séparément les distances connues et les livraisons effectuées.
2. Appliquez le même filtre aux deux sommes et convertissez les mètres en kilomètres.

</details>
