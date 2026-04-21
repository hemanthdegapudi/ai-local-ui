# api/routes.py
# Route definitions only — no business logic here.
# Each route calls a service function and returns a typed response.

from fastapi import APIRouter

from models.schemas import HealthResponse, OllamaStatusResponse, OllamaModelsResponse
from services.ollama_service import check_ollama_status, get_models

router = APIRouter()


@router.get("/health", response_model=HealthResponse)
def health_check():
    """Quick check that the backend itself is alive."""
    return HealthResponse(status="ok")


@router.get("/ollama/status", response_model=OllamaStatusResponse)
def ollama_status():
    """Check whether Ollama is currently running and reachable."""
    is_running = check_ollama_status()
    return OllamaStatusResponse(ollama_running=is_running)


@router.get("/ollama/models", response_model=OllamaModelsResponse)
def ollama_models():
    """
    Fetch all models available in Ollama.
    Returns an empty list if Ollama is not running — never errors out.
    """
    models = get_models()
    return OllamaModelsResponse(models=models)