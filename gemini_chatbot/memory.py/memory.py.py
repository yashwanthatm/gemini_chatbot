import json
import os

MEMORY_FILE = "chat_memory.json"


def load_memory():
    if not os.path.exists(MEMORY_FILE):
        return []

    with open(MEMORY_FILE, "r") as f:
        return json.load(f)


def save_memory(history):
    with open(MEMORY_FILE, "w") as f:
        json.dump(history, f, indent=2)


def add_message(role, content):
    history = load_memory()
    history.append({"role": role, "parts": [content]})
    save_memory(history)
    return history
