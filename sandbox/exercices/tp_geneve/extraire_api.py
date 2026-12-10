from pathlib import Path
from urllib.request import urlopen


API = "http://api-geneve:3000"
EXTRAITS = Path("/atelier/data/tp_geneve/extraits")


def extraire_referentiels() -> None:
    """Récupère les réponses de l’API avant de les enregistrer telles quelles."""
    reponses = {}
    for nom in ("zones", "tournees"):
        with urlopen(f"{API}/{nom}", timeout=10) as reponse:
            reponses[nom] = reponse.read()

    for nom, contenu in reponses.items():
        destination = EXTRAITS / f"{nom}.json"
        destination.write_bytes(contenu)
        print(f"Extrait enregistré dans {destination}")


if __name__ == "__main__":
    extraire_referentiels()
