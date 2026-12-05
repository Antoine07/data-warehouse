---
marp: true
html: true
---

## QCM — Grain

Quel grain conserve `sales_clean` ?

- **A.** Une ligne par produit
- **B.** Une ligne par vente retenue
- **C.** Une ligne par catégorie

<details><summary>Réponse expliquée</summary>

**B.** Les ventes restent disponibles avant leur agrégation.

</details>

---

## QCM — Persistance

Quelle table peut être retrouvée après fermeture de la connexion ?

- **A.** Une table de `:memory:`
- **B.** Un DataFrame non sauvegardé
- **C.** Une table créée dans `shop.duckdb`

<details><summary>Réponse expliquée</summary>

**C.** Le fichier stocke les tables persistantes.

</details>

---

## QCM — Remises

Que signifie `discount_missing = TRUE` quand `discount = 0` ?

- **A.** La remise était absente dans l’export
- **B.** Le zéro était saisi dans l’export
- **C.** Le prix a échoué au contrôle

<details><summary>Réponse expliquée</summary>

**A.** Le taux appliqué est celui de la règle métier et le booléen conserve son origine.

</details>

---

## QCM — Jointure

Quelle jointure garde une vente qui n’a aucune fiche produit ?

- **A.** Une jointure interne
- **B.** Une jointure gauche depuis les ventes
- **C.** Une jointure croisée

<details><summary>Réponse expliquée</summary>

**B.** La vente de gauche reste visible avec des attributs de catalogue à NULL.

</details>

---

## QCM — Cumul

Quel ordre utiliser pour le diagramme de Pareto ?

- **A.** Par identifiant de vente
- **B.** Dans l’ordre du CSV
- **C.** Par chiffre d’affaires décroissant, puis par code produit en cas d’égalité

<details><summary>Réponse expliquée</summary>

**C.** Le cumul doit commencer par les produits qui contribuent le plus.

</details>
