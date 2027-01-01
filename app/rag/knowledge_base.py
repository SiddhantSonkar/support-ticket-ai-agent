import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[2]

KNOWLEDGE_BASE_PATH = (
    BASE_DIR
    / "data"
    / "knowledge_base.json"
)


def load_knowledge_base() -> list[dict]:
    if not KNOWLEDGE_BASE_PATH.exists():
        raise FileNotFoundError(
            f"Knowledge base not found: "
            f"{KNOWLEDGE_BASE_PATH}"
        )

    with open(
        KNOWLEDGE_BASE_PATH,
        "r",
        encoding="utf-8",
    ) as file:
        return json.load(file)