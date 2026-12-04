Chaque livraison reçoit 400 centimes de part fixe. Répartissez les 3 600 centimes variables selon les poids 2, 3 et 5 kg.

| Livraison | Fixe | Variable | Coût en centimes |
| --- | ---: | ---: | ---: |
| L001 | 400 | 720 | 1 120 |
| L002 | 400 | 1 080 | 1 480 |
| L003 | 400 | 1 800 | 2 200 |

Dans le test, vérifiez `costs.to_dict() == {"L001": 1120, "L002": 1480, "L003": 2200}`. Deux chargements conservent trois lignes et 4 800 centimes.
