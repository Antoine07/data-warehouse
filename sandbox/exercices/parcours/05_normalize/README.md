# Exercice 05 — Rendre les valeurs comparables

`05_normalize/task.sql` · `python run.py 05`

Reprenez `raw.deliveries` de l’étape 04. Complétez `staging.typed` en gardant `source_line` et une ligne par export. Retirez les espaces de bord des codes et du statut, puis passez-les en majuscules. Convertissez `promised_at`, `delivered_at` et `exported_at` en instants et `cost_chf` en décimal à deux chiffres après la virgule. Utilisez `NULL` pour un horaire absent, un instant sans fuseau ou un montant illisible.

Montrez les valeurs de L005, L008 et L009 avant et après typage. Retrouvez le jour local de remise de L005 à Genève.

**À rendre.** La table typée et la comparaison avant/après pour les trois livraisons demandées.

<details><summary>Deux indices si besoin</summary>

1. `upper(trim(...))` normalise une clé. `replace` harmonise le séparateur décimal.
2. Réutilisez la macro fournie pour les instants. `AT TIME ZONE 'Europe/Zurich'` donne l’heure locale d’un instant.

</details>
