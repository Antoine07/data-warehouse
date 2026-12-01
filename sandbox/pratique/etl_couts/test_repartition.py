from repartition import repartir_cout


def test_repartition_tournee():
    colis = {"L001": (2, "kg"), "L002": (3000, "g"), "L003": (5, "kg")}

    couts = repartir_cout(colis, total_centimes=4800, fixe_centimes=1200)

    assert sum(couts.values()) == 4800
    assert couts["L001"] == 1120
    # Ajoutez ici vos deux montants calculés sur papier pour L002 et L003.
