"""Herramientas locales para archivos del agente."""

from datetime import datetime
from pathlib import Path
import re


BASE_DIR = Path(__file__).resolve().parent
DATOS_DIR = BASE_DIR / "datos"
RESULTADOS_DIR = BASE_DIR / "resultados"


def validar_nombre(nombre: str) -> str:
    """Convierte un nombre simple en un nombre de archivo de texto seguro."""
    nombre = nombre.strip()
    if nombre.lower().endswith(".txt"):
        nombre = nombre[:-4]
    nombre = re.sub(r"[^a-zA-Z0-9áéíóúÁÉÍÓÚñÑ_-]+", "_", nombre).strip("_ .")
    if not nombre or nombre in {".", ".."}:
        raise ValueError("Ingrese un nombre de archivo válido.")
    return f"{nombre}.txt"


def guardar_resultado(contenido: str, nombre: str) -> Path:
    if not contenido.strip():
        raise ValueError("No hay contenido para guardar.")
    RESULTADOS_DIR.mkdir(parents=True, exist_ok=True)
    ruta = RESULTADOS_DIR / validar_nombre(nombre)
    encabezado = f"Generado: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
    ruta.write_text(encabezado + contenido.strip() + "\n", encoding="utf-8")
    return ruta


def leer_proyecto(nombre: str) -> str:
    """Lee exclusivamente archivos .txt de datos/ o resultados/."""
    archivo = validar_nombre(nombre)
    for carpeta in (DATOS_DIR, RESULTADOS_DIR):
        ruta = carpeta / archivo
        if ruta.is_file():
            return ruta.read_text(encoding="utf-8")
    raise FileNotFoundError(
        f"No se encontró '{archivo}' en las carpetas datos o resultados."
    )


def listar_archivos() -> list[str]:
    encontrados: list[str] = []
    for carpeta in (DATOS_DIR, RESULTADOS_DIR):
        if carpeta.exists():
            encontrados.extend(f"{carpeta.name}/{p.name}" for p in carpeta.glob("*.txt"))
    return sorted(encontrados)
