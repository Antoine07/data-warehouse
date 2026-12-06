---
marp: true
html: true
---

## QCM — Repérer un ETL

Un script lit un CSV. pandas calcule les valeurs dérivées, puis le script écrit le résultat dans DuckDB. Quel enchaînement met-il en œuvre ?

- **A.** Un ELT
- **B.** Un ETL
- **C.** Une consultation de données déjà préparées

<details><summary>Réponse expliquée</summary>

**B.** Le script extrait le fichier, transforme les données avec pandas et charge ensuite le résultat.

</details>

---

## QCM — Rejouer une transformation

Une règle de calcul change après le chargement du lot brut dans DuckDB. Que faut-il reprendre pour recalculer la table de résultats ?

- **A.** Les données publiées dans le dashboard
- **B.** Les seuls indicateurs qui changent
- **C.** Le lot brut et la règle de calcul mise à jour

<details><summary>Réponse expliquée</summary>

**C.** La table brute fournit les données du calcul. On peut relancer la transformation avec la nouvelle règle sur le même lot.

</details>
