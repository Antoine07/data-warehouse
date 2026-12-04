# Exercice 01 — Nettoyer et charger les ventes

1. Dans `nettoyer.py`, recherchez les lignes où `discount` est manquante et affichez les identifiants trouvés.
2. Enregistrez le masque dans `discount_missing`, puis remplacez les remises absentes par zéro.
3. Calculez `net_amount`, arrondi à deux décimales, puis chargez `fact_sales` dans le schéma `atelier_ventes`. Utilisez `to_sql` avec `index=False` et relisez la table pour vérifier le chargement.

**Question.** Pourquoi une remise de 20 % multiplie-t-elle le montant brut par 0,8 ?

**Exécution.** Depuis `/atelier`, lancez `python exercices/ventes_postgres/01_nettoyer/nettoyer.py`.

**À rendre.** Le script, les identifiants des remises absentes et le total net des six ventes.
