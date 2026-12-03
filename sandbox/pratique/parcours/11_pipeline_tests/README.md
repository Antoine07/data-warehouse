# Exercice 11 — Un total juste suffit-il ?

`11_pipeline_tests/test_pipeline.py` · `python run.py 11`

Le premier test ouvre la base en lecture seule. Vérifiez que chaque ligne brute apparaît une fois dans l’audit, que les clés du fait sont uniques et que la somme des effectifs du mart retrouve les livraisons évaluables du fait.

Ajoutez une valeur témoin calculée à la main pour T-B dans `mart.gps`. Faites échouer ce test en modifiant temporairement la valeur attendue, puis rétablissez-la. Rendez la cause de l’échec et les tests au vert.

**À rendre.** Les tests et le résultat d’un échec volontaire du contrôle GPS.

<details><summary>Deux indices si besoin</summary>

1. Comparez les identifiants de ligne triés, doublons compris.
2. `fetchone()[0]` extrait un scalaire. `pytest.approx` compare des décimaux approchés.

</details>
