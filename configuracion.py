"""Configuración central de la conexión con LM Studio."""

import os
from typing import Any

try:
    from dotenv import load_dotenv
except ImportError:  # Permite pruebas aisladas antes de instalar dependencias.
    def load_dotenv() -> bool:
        return False

load_dotenv()

LM_STUDIO_BASE_URL = os.getenv("LM_STUDIO_BASE_URL", "http://localhost:1234/v1")
LM_STUDIO_API_KEY = os.getenv("LM_STUDIO_API_KEY", "lm-studio")
LM_STUDIO_MODEL = os.getenv("LM_STUDIO_MODEL", "modelo-local")
LM_STUDIO_PORT = 1234


def crear_cliente() -> Any:
    """Crea el cliente compatible con la API OpenAI de LM Studio."""
    try:
        from openai import OpenAI
    except ImportError as error:
        raise RuntimeError(
            "Falta la biblioteca 'openai'. Ejecute: pip install -r requirements.txt"
        ) from error
    return OpenAI(
        base_url=LM_STUDIO_BASE_URL,
        api_key=LM_STUDIO_API_KEY,
        timeout=60.0,
        max_retries=0,
    )
