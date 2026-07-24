"""Agente conversacional para planificación de proyectos informáticos."""

from typing import Any

from configuracion import LM_STUDIO_MODEL, crear_cliente


INSTRUCCION_SISTEMA = """Eres un agente especializado en planificación y gerencia de
proyectos informáticos. Analiza la información proporcionada e identifica actividades,
fases, riesgos, mitigaciones, prioridades y próximos pasos. Responde en español, de
forma organizada, realista y profesional. No inventes datos: señala claramente la
información ausente y los supuestos. Para un análisis de proyecto usa siempre estas
secciones: Resumen ejecutivo, Actividades principales, Fases propuestas, Riesgos,
Recomendaciones para reducir riesgos, Prioridades de ejecución y Próxima acción."""


class AgenteProyectos:
    """Mantiene la memoria en ejecución y consulta el modelo local."""

    def __init__(self, cliente: Any | None = None, modelo: str = LM_STUDIO_MODEL) -> None:
        self.cliente = cliente or crear_cliente()
        self.modelo = modelo
        self.historial: list[dict[str, str]] = [
            {"role": "system", "content": INSTRUCCION_SISTEMA}
        ]
        self.ultimo_resultado = ""

    def consultar(self, mensaje: str) -> str:
        mensaje = mensaje.strip()
        if not mensaje:
            raise ValueError("La consulta no puede estar vacía.")

        self.historial.append({"role": "user", "content": mensaje})
        try:
            respuesta = self.cliente.chat.completions.create(
                model=self.modelo,
                messages=self.historial,
                temperature=0.3,
            )
            contenido = (respuesta.choices[0].message.content or "").strip()
            if not contenido:
                raise RuntimeError("El modelo devolvió una respuesta vacía.")
        except Exception:
            # Una petición fallida no debe contaminar la memoria conversacional.
            self.historial.pop()
            raise

        self.historial.append({"role": "assistant", "content": contenido})
        self.ultimo_resultado = contenido
        return contenido

    def historial_visible(self) -> list[dict[str, str]]:
        """Devuelve la conversación sin exponer la instrucción interna."""
        return self.historial[1:]
