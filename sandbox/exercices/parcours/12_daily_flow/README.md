# Exercice 12 — Rejouer le bilan du matin

`12_daily_flow/flow.py` · `python run.py 12`

Le lanceur fournit `run_step(number)`. Complétez la fonction `run` pour rejouer 04 à 10 puis les contrôles 11. Affichez « Bilan validé » uniquement si tout réussit. Relancez deux fois et comparez le volume RAW, les clés et les effectifs du mart.

Simulez l’échec du test GPS, vérifiez que le message disparaît et rétablissez le test. Livrez à l’exploitation votre priorité, une réserve et le contrôle qui protège votre décision. En option, décorez `run` avec `@flow` dans l’image Prefect.

Présentez la tournée à examiner avec son taux et son effectif. Signalez une limite liée au GPS ou au faible nombre de cas. Montrez une ligne source, sa décision dans l’audit et sa contribution éventuelle au bilan. Relancez le flux et vérifiez le bilan obtenu.

**À rendre.** Le flux rejouable, le contrôle d’échec et la recommandation chiffrée.

<details><summary>Deux indices si besoin</summary>

1. La borne finale de `range` est exclue. L’étape 12 ne doit jamais s’appeler elle-même.
2. Laissez remonter l’exception du contrôle. Un message placé après la boucle ne s’affiche qu’en cas de succès.

</details>
