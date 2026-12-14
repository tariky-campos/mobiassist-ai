import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def carregar_conhecimento():
    with open(
        DATA_DIR / "plataforma.json",
        encoding="utf-8"
    ) as arquivo:
        plataforma = json.load(arquivo)

    with open(
        DATA_DIR / "faq.json",
        encoding="utf-8"
    ) as arquivo:
        faq = json.load(arquivo)

    return {
        "plataforma": plataforma,
        "faq": faq
    }