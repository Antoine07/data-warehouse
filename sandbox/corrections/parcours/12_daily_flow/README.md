```python
def run(run_step):
    for number in range(4, 12):
        run_step(number)
    print("Bilan validé")
```

Le message suit les contrôles. Une exception à l’étape 11 interrompt la boucle avant son affichage. Deux passages valides retrouvent **15 lignes brutes**, **7 faits** et **6 livraisons évaluables**.
