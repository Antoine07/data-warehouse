# Exercice 05 — Rendre les valeurs comparables

`05_normalize/task.sql` · `python run.py 05`

Complétez `staging.typed` sans perdre de ligne. Normalisez les codes (espaces de bord et casse), les trois instants et le coût en CHF à deux décimales. Une date sans fuseau, une heure absente ou un montant illisible reste `NULL`.

Montrez les valeurs de L005, L008 et L009 avant et après typage. Retrouvez le jour local de remise de L005 à Genève.

**À rendre.** La table typée et la comparaison avant/après pour les trois livraisons demandées.

<details><summary>Deux indices si besoin</summary>

1. `upper(trim(...))` normalise une clé. `replace` harmonise le séparateur décimal.
2. Réutilisez la macro fournie pour les instants. `AT TIME ZONE 'Europe/Zurich'` donne l’heure locale d’un instant.

</details>
