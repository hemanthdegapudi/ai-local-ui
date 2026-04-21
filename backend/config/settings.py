# config/settings.py
# Central place for all configuration — no hardcoded values elsewhere

OLLAMA_BASE_URL = "http://localhost:11434"
OLLAMA_TAGS_ENDPOINT = f"{OLLAMA_BASE_URL}/api/tags"

OLLAMA_TIMEOUT = 3  # seconds — fast fail if Ollama isn't running

APP_TITLE = "Local AI Backend"
APP_VERSION = "0.1.0"