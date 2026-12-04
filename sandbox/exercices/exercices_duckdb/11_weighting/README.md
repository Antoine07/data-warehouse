# Tester un dénominateur vide et des volumes inégaux

Écrivez deux tests indépendants de votre requête de l’exercice 4. Dans le premier, retirez les livraisons effectuées et gardez l’annulation. Le taux attendu est inconnu. Dans le second, ajoutez deux livraisons ponctuelles à T-B. Écrivez le résultat attendu en comptant les livraisons sur papier.

**Contrôle.** La seconde base comporte cinq livraisons évaluables, dont quatre ponctuelles. Votre test doit détecter une implémentation qui renverrait la moyenne simple des pourcentages des tournées.

Écrivez le test dans `test_weighting.py`, puis lancez `python -m pytest -q 11_weighting/test_weighting.py` depuis `/atelier/exercices/exercices_duckdb`.
