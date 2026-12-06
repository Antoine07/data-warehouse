---
marp: true
html: true
---

## QCM — ETL et ELT

Dans le traitement ELT de l’atelier, où le coût brut est-il converti ?

- **A.** Dans DuckDB après chargement dans RAW
- **B.** Dans pandas avant toute écriture
- **C.** Dans le logiciel de dispatch

<details><summary>Réponse expliquée</summary>

**A.** Le lot brut est d’abord chargé, puis transformé en SQL.

</details>

---

## QCM — Versions

Deux versions de L011 partagent la date d’export la plus récente. Où vérifier leurs coûts d’origine ?

- **A.** Dans le mart des tournées
- **B.** Dans RAW
- **C.** Dans la dimension des zones

<details><summary>Réponse expliquée</summary>

**B.** RAW garde les deux lignes et leurs valeurs d’origine.

</details>

---

## QCM — Annulations

Quelle table conserve L004 pour permettre le suivi des annulations ?

- **A.** Le bilan de ponctualité filtré sur les livraisons effectuées
- **B.** La dimension des zones
- **C.** La table de faits

<details><summary>Réponse expliquée</summary>

**C.** Le statut d’annulation reste dans le fait, avec une ponctualité inconnue.

</details>

---

## QCM — GPS

Si L006 disparaît à la jointure alors qu’elle a été livrée sans trace, que devient le dénominateur de couverture de T-B ?

- **A.** Il passe de deux livraisons à une
- **B.** Il passe de deux à trois
- **C.** Il reste à deux

<details><summary>Réponse expliquée</summary>

**A.** La couverture serait artificiellement de 100 % au lieu de 50 %.

</details>

---

## QCM — Orchestration

Quand afficher « Bilan validé » ?

- **A.** Dès que RAW est chargé
- **B.** Après l’agrégation, avant les tests
- **C.** Après la réussite des contrôles

<details><summary>Réponse expliquée</summary>

**C.** Un échec de test interrompt l’exécution avant le message de succès.

</details>
