# services/ollama_service.py
# All Ollama communication lives here.
# Routes call these functions — routes never talk to Ollama directly.

import requests
from typing import List

from config.settings import OLLAMA_TAGS_ENDPOINT, OLLAMA_TIMEOUT


def check_ollama_status() -> bool:
    """
    Returns True if Ollama is reachable, False otherwise.
    Uses a short timeout so the API response stays fast.
    """
    try:
        response = requests.get(OLLAMA_TAGS_ENDPOINT, timeout=OLLAMA_TIMEOUT)
        return response.status_code == 200
    except requests.exceptions.ConnectionError:
        return False  # Ollama not running
    except requests.exceptions.Timeout:
        return False  # Ollama too slow / hung
    except Exception:
        return False  # Catch-all — never crash the server


def get_models() -> List[str]:
    """
    Returns a list of model names available in Ollama.
    Returns an empty list if Ollama is unreachable or returns bad data.

    Ollama response shape:
    {
        "models": [
            { "name": "llama3:latest", ... },
            ...
        ]
    }
    """
    try:
        response = requests.get(OLLAMA_TAGS_ENDPOINT, timeout=OLLAMA_TIMEOUT)
        response.raise_for_status()

        data = response.json()
        models = data.get("models", [])

        # Extract just the name field from each model object
        return [m["name"] for m in models if "name" in m]

    except requests.exceptions.RequestException:
        return []  # Network error — return empty, don't crash
    except (KeyError, ValueError):
        return []  # Bad JSON or unexpected shape — return empty
    except Exception:
        return []  # Catch-all