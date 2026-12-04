# Exercice 08 — Construire une étoile sans multiplier les coûts

`08_star_schema/task.sql` · `python run.py 08`

Créez `warehouse.dim_zone(zone_id, zone_name)` depuis `raw.zones` et `warehouse.dim_route(route_id)` depuis les tournées admises. Une clé apparaît une seule fois par dimension.

Dans `warehouse.fact_delivery`, gardez les lignes admises, y compris les annulations. Conservez leurs colonnes et ajoutez `on_time`, vrai si la remise a lieu au plus tard à l’heure promise, inconnu si elle manque. Comparez l’effectif et la somme des coûts avant et après les deux jointures.

**À rendre.** Les deux dimensions, la table de faits et le contrôle avant/après jointure.

<details><summary>Deux indices si besoin</summary>

1. Regroupez les clés répétées avec `DISTINCT`. Le libellé source s’appelle `libelle`.
2. Une comparaison SQL avec `NULL` reste inconnue. Vérifiez aussi le nombre de clés distinctes.

</details>
