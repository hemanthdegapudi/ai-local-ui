# models/schemas.py
# Pydantic models define the shape of every API response.
# If a response changes shape, update it here — one source of truth.

from pydantic import BaseModel
from typing import List


class HealthResponse(BaseModel):
    status: str  # always "ok"


class OllamaStatusResponse(BaseModel):
    ollama_running: bool


class OllamaModelsResponse(BaseModel):
    models: List[str]