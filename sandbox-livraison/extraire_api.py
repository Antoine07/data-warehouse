from pathlib import Path
from urllib.request import urlopen


API_URL = "http://api-geneve:3000"
EXTRACTS_DIR = Path(__file__).parent / "data" / "extraits"


def fetch_references() -> None:
    """Récupère les réponses de l’API avant de les enregistrer telles quelles."""
    responses = {}
    for name in ("zones", "tournees"):
        with urlopen(f"{API_URL}/{name}", timeout=10) as response:
            responses[name] = response.read()

    EXTRACTS_DIR.mkdir(exist_ok=True)
    for name, content in responses.items():
        destination = EXTRACTS_DIR / f"{name}.json"
        destination.write_bytes(content)
        print(f"Extrait enregistré dans {destination}")


if __name__ == "__main__":
    fetch_references()
