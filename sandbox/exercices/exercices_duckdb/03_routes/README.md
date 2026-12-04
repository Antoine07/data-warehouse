# Comparer les coûts et les effectifs par tournée

Dans `query.sql`, gardez les livraisons effectuées. Pour chaque tournée, renvoyez son code, le nombre de livraisons dont les deux heures sont connues, le nombre de ponctuelles et le coût total. Calculez la ligne T-A à la main.

**Contrôle.** Le total de T-A vaut 27,50 CHF. Un `COUNT` appliqué à un booléen compte aussi les valeurs fausses. Comment compter seulement les ponctuelles ?

Depuis `/atelier/exercices/exercices_duckdb`, lancez `python run_query.py 03_routes/query.sql`.
