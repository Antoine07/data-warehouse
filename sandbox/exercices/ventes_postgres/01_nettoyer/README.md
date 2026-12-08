# Exercice 01 — Nettoyer et charger les ventes

Le **montant net** d’une vente vaut quantité × prix unitaire × (1 − taux de remise).

1. Dans `nettoyer.py`, recherchez les lignes où `discount` est manquante et affichez les identifiants trouvés.
2. Enregistrez le masque dans `discount_missing`, puis remplacez les remises absentes par zéro.
3. Calculez `net_amount`, arrondi à deux décimales. Affichez les identifiants et les montants nets dans pandas.
4. Chargez `atelier_ventes.fact_sales` avec `to_sql`. Relisez la table avec `pd.read_sql` et vérifiez que le nombre de ventes et le total net correspondent à ceux du DataFrame.

<details><summary>Indice · Adapter l’exemple aux ventes</summary>

Reprenez l’appel à `to_sql` vu dans le rappel. Le bloc `with engine.begin()` du fichier de départ fournit la connexion à passer pour le chargement.

</details>

**Question.** Pourquoi une remise de 20 % multiplie-t-elle le montant brut par 0,8 ?

**Exécution.** Depuis `/atelier`, lancez `python exercices/ventes_postgres/01_nettoyer/nettoyer.py`.

**À rendre.** Le script, les identifiants des remises absentes et le total net des six ventes.
