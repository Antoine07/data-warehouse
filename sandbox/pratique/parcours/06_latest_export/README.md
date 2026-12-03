# Exercice 06 — Quelle version fait foi ?

`06_latest_export/task.sql` · `python run.py 06`

Dans `staging.versions`, conservez toutes les lignes typées. Ajoutez `version_issue`. Une ligne plus ancienne vaut `version_ancienne`. Si plusieurs lignes partagent le dernier instant, marquez-les toutes `version_ambigue`. Une dernière version unique garde `NULL`.

Affichez les lignes de L002 et L011 avec les instants, les coûts et la décision. Expliquez le risque d’un choix arbitraire.

**À rendre.** La table des versions et les décisions pour L002 et L011.

<details><summary>Deux indices si besoin</summary>

1. Comparez chaque export au maximum de sa livraison.
2. Comptez les lignes par couple identifiant et instant. Traitez les anciennes versions en premier.

</details>
