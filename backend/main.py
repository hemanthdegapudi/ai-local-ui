# main.py
# Entry point — creates the FastAPI app and wires up routes.
# Run with: uvicorn main:app --reload

from fastapi import FastAPI
from api.routes import router
from config.settings import APP_TITLE, APP_VERSION

app = FastAPI(
    title=APP_TITLE,
    version=APP_VERSION,
    description="Local AI backend — Step 1: Ollama detection and model listing.",
)

app.include_router(router)