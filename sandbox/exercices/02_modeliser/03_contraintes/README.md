# Exercice — Reconnaître la contrainte en cause

Dans `exemple_livraison`, L001 existe déjà et la dimension contient le véhicule 1. Le véhicule 99 est absent. Pour chaque ligne, dites si elle serait acceptée et nommez la contrainte qui explique un refus.

| Livraison | Véhicule | Distance |
| --- | ---: | ---: |
| L001 | 1 | 3200 |
| L006 | 1 | `NULL` |
| L007 | 1 | −250 |
| L008 | 99 | 0 |

**À rendre.** Quatre décisions motivées. Considérez chaque ligne séparément.
