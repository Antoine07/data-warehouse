# Exercice 06 — Quelle version fait foi ?

`06_latest_export/task.sql` · `python run.py 06`

À partir de `staging.typed`, créez `staging.versions` avec toutes les lignes et la colonne `version_issue`. Pour chaque `delivery_id`, comparez `exported_at` au dernier instant d’export. Une ligne plus ancienne reçoit `version_ancienne`. Si plusieurs lignes partagent le dernier instant, marquez-les toutes `version_ambigue`. Une dernière version unique garde `NULL`.

Affichez les lignes de L002 et L011 avec les instants, les coûts et la décision. Expliquez le risque d’un choix arbitraire.

**À rendre.** La table des versions et les décisions pour L002 et L011.

<details><summary>Deux indices si besoin</summary>

1. Comparez chaque export au maximum de sa livraison.
2. Comptez les lignes par couple identifiant et instant. Traitez les anciennes versions en premier.

</details>
