# Exercice 08 — Construire une étoile sans multiplier les coûts

`08_star_schema/task.sql` · `python run.py 08`

Reprenez `staging.audit` de l’étape 07. Une ligne est admise quand `reason` vaut `NULL`. Créez `warehouse.dim_zone(zone_id, zone_name)` depuis `raw.zones` et `warehouse.dim_route(route_id)` à partir des tournées des lignes admises. Vérifiez l’unicité des clés dans chaque dimension.

Dans `warehouse.fact_delivery`, gardez une ligne par livraison admise, annulations comprises. Conservez ses colonnes et ajoutez `on_time`, vrai si `delivered_at` est antérieur ou égal à `promised_at`, inconnu si l’heure de remise manque. Joignez le fait à la zone et à la tournée par leurs clés. Comparez le nombre de lignes et la somme des coûts avec le fait avant jointure.

**À rendre.** Les deux dimensions, la table de faits et le contrôle avant/après jointure.

<details><summary>Deux indices si besoin</summary>

1. Regroupez les clés répétées avec `DISTINCT`. Le libellé source s’appelle `libelle`.
2. Une comparaison SQL avec `NULL` reste inconnue. Vérifiez aussi le nombre de clés distinctes.

</details>
