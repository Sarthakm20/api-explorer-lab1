import json
from pathlib import Path

CONVERSATION_DIR = Path("conversations")
CONVERSATION_FILE = CONVERSATION_DIR / "chat1.json"

DEFAULT_SYSTEM_PROMPT = "You are a helpful assistant."


def load_history(path):

    if not path.exists():
        return [{"role": "system", "content": DEFAULT_SYSTEM_PROMPT}]

    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        print(f"Warning: {path} is corrupted or not valid JSON. Starting a fresh conversation.")
        return [{"role": "system", "content": DEFAULT_SYSTEM_PROMPT}]


def save_history(path, messages):
    """Save the full conversation to disk, creating the folder if needed."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(messages, f, indent=2)