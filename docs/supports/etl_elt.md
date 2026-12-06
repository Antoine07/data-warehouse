---
marp: true
html: true
---

# ETL · Calculer avant le chargement

Un ETL extrait les données, les transforme, puis charge le résultat. Un script peut lire les relevés d’un compteur avec pandas, calculer la consommation entre chaque paire de relevés et charger les intervalles obtenus dans DuckDB.

<figure class="course-diagram prep-flow" aria-label="Ordre des opérations dans un ETL">
  <div class="prep-output"><strong>Extraire</strong><span>Lire le fichier de relevés</span></div>
  <span aria-hidden="true">→</span>
  <div class="prep-output"><strong>Transformer</strong><span>Calculer les intervalles avec pandas</span></div>
  <span aria-hidden="true">→</span>
  <div class="prep-output"><strong>Charger</strong><span>Écrire la table des intervalles</span></div>
</figure>

---

## ELT · Calculer après le chargement

Un ELT extrait les données et charge les relevés d’origine dans une table brute. Une requête SQL lit ensuite cette table pour calculer les intervalles et produit une table de résultats.

<figure class="course-diagram prep-flow" aria-label="Ordre des opérations dans un ELT">
  <div class="prep-output"><strong>Extraire</strong><span>Lire le fichier de relevés</span></div>
  <span aria-hidden="true">→</span>
  <div class="prep-output"><strong>Charger</strong><span>Créer la table brute dans DuckDB</span></div>
  <span aria-hidden="true">→</span>
  <div class="prep-output"><strong>Transformer</strong><span>Calculer les intervalles en SQL</span></div>
</figure>

Conservez un identifiant de lot pour retrouver les relevés qui ont servi au calcul. Si une règle de calcul évolue, vous pouvez repartir du lot brut.

---

## Exercice — Repérer les étapes d’un pipeline

Dans le script fourni, repérez la lecture du fichier, le calcul du débit et la création de la table. Dessinez l’ordre des opérations puis indiquez où aurait lieu le calcul dans la variante ELT.

[Énoncé de l’exercice](../../sandbox/exercices/mise_en_route/01_water_meter/README.md)
