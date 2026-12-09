# Exercice 12 — Rejouer le bilan du matin

`12_daily_flow/flow.py` · `python run.py 12`

**Départ.** Les scripts 04 à 10 et les tests 11 doivent fonctionner séparément. Le lanceur fournit `run_step(number)` à votre fonction `run`.

1. **Ordonnez le flux.** Appelez les étapes 04 à 10, puis les tests de l’étape 11. Affichez « Bilan validé » après le succès des contrôles.
2. **Rejouez le lot.** Lancez le flux deux fois. Comparez le volume RAW, l’unicité des clés du fait et les effectifs de `mart.routes`.
3. **Vérifiez un échec.** Forcez temporairement l’échec du test GPS de l’étape 11. Observez le message affiché par le flux, rétablissez le test et relancez.
4. **Présentez le bilan.** Justifiez la tournée à examiner avec son taux, son effectif et une limite liée au volume ou au GPS. Suivez une ligne de la source à sa décision dans l’audit et, si elle est retenue, au bilan.

En option, décorez `run` avec `@flow` dans l’image Prefect.

**À rendre.** Le script, les contrôles des deux relances, l’observation sur l’échec et la recommandation argumentée.

<details><summary>Deux indices si besoin</summary>

1. La borne finale de `range` est exclue. L’étape 12 ne doit jamais s’appeler elle-même.
2. Laissez remonter l’exception du contrôle. Un message placé après la boucle ne s’affiche qu’en cas de succès.

</details>
