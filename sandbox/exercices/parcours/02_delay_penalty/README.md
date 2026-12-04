# Exercice 02 — Un grand retard ou deux petits ?

`02_delay_penalty/task.py` · `python run.py 02`

L’exploitation simule une pénalité `P(r) = 0,04 × r²` en CHF pour un retard r en minutes. Comparez à la main une remise en retard de 10 min et deux de 5 min.

À partir de `staging.sample`, ajoutez `penalty_chf` dans pandas et chargez `staging.scored`. Gardez toutes les colonnes. Justifiez l’effet du carré et le traitement de L004. Cette simulation ne modifie aucun coût réel.

**À rendre.** La table `staging.scored` et le calcul des deux scénarios.

<details><summary>Deux indices si besoin</summary>

1. Calculez chaque pénalité avant de sommer.
2. En Python, `** 2` élève une valeur au carré.

</details>
