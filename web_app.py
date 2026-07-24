"""Servidor web local para el agente de proyectos."""

from __future__ import annotations

import json
import threading
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

from agente import AgenteProyectos
from configuracion import LM_STUDIO_BASE_URL, LM_STUDIO_MODEL
from herramientas import guardar_resultado


RAIZ = Path(__file__).resolve().parent
INTERFAZ = RAIZ / "web" / "index.html"
HOST = "127.0.0.1"
PORT = 8000


class EstadoAplicacion:
    def __init__(self) -> None:
        self.agente: AgenteProyectos | None = None
        self.bloqueo = threading.Lock()

    def obtener_agente(self) -> AgenteProyectos:
        if self.agente is None:
            self.agente = AgenteProyectos()
        return self.agente

    def reiniciar(self) -> None:
        self.agente = None


estado = EstadoAplicacion()


class ManejadorWeb(BaseHTTPRequestHandler):
    server_version = "AgenteProyectos/1.0"

    def log_message(self, formato: str, *args: Any) -> None:
        print(f"[web] {self.address_string()} - {formato % args}")

    def responder_json(self, datos: dict[str, Any], codigo: int = 200) -> None:
        cuerpo = json.dumps(datos, ensure_ascii=False).encode("utf-8")
        self.send_response(codigo)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(cuerpo)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(cuerpo)

    def leer_json(self) -> dict[str, Any]:
        longitud = int(self.headers.get("Content-Length", "0"))
        if longitud <= 0 or longitud > 1_000_000:
            raise ValueError("Solicitud vacía o demasiado grande.")
        try:
            datos = json.loads(self.rfile.read(longitud).decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as error:
            raise ValueError("El contenido enviado no es JSON válido.") from error
        if not isinstance(datos, dict):
            raise ValueError("Se esperaba un objeto JSON.")
        return datos

    def do_GET(self) -> None:
        if self.path in ("/", "/index.html"):
            contenido = INTERFAZ.read_bytes()
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(contenido)))
            self.end_headers()
            self.wfile.write(contenido)
            return
        if self.path == "/api/status":
            try:
                cliente = estado.obtener_agente().cliente
                modelos = cliente.models.list()
                disponibles = [modelo.id for modelo in modelos.data]
                conectado = LM_STUDIO_MODEL in disponibles
                self.responder_json({
                    "conectado": conectado,
                    "modelo": LM_STUDIO_MODEL,
                    "base_url": LM_STUDIO_BASE_URL,
                })
            except Exception as error:
                self.responder_json({
                    "conectado": False,
                    "modelo": LM_STUDIO_MODEL,
                    "error": str(error),
                })
            return
        if self.path == "/api/history":
            agente = estado.obtener_agente()
            self.responder_json({"mensajes": agente.historial_visible()})
            return
        self.responder_json({"error": "Ruta no encontrada."}, HTTPStatus.NOT_FOUND)

    def do_POST(self) -> None:
        try:
            datos = self.leer_json()
            if self.path == "/api/project":
                self.analizar_proyecto(datos)
            elif self.path == "/api/chat":
                self.consultar(datos)
            elif self.path == "/api/save":
                self.guardar(datos)
            elif self.path == "/api/reset":
                with estado.bloqueo:
                    estado.reiniciar()
                self.responder_json({"ok": True})
            else:
                self.responder_json({"error": "Ruta no encontrada."}, HTTPStatus.NOT_FOUND)
        except ValueError as error:
            self.responder_json({"error": str(error)}, HTTPStatus.BAD_REQUEST)
        except Exception as error:
            self.responder_json({"error": self.mensaje_error(error)}, HTTPStatus.BAD_GATEWAY)

    @staticmethod
    def requerido(datos: dict[str, Any], campo: str) -> str:
        valor = str(datos.get(campo, "")).strip()
        if not valor:
            raise ValueError(f"El campo '{campo}' es obligatorio.")
        return valor

    def analizar_proyecto(self, datos: dict[str, Any]) -> None:
        campos = {
            "Nombre": self.requerido(datos, "nombre"),
            "Objetivo general": self.requerido(datos, "objetivo"),
            "Duración estimada": self.requerido(datos, "duracion"),
            "Recursos disponibles": self.requerido(datos, "recursos"),
            "Restricciones": self.requerido(datos, "restricciones"),
            "Principales entregables": self.requerido(datos, "entregables"),
        }
        mensaje = "Genera el análisis completo del siguiente proyecto:\n\n" + "\n".join(
            f"{clave}: {valor}" for clave, valor in campos.items()
        )
        with estado.bloqueo:
            respuesta = estado.obtener_agente().consultar(mensaje)
        self.responder_json({"respuesta": respuesta})

    def consultar(self, datos: dict[str, Any]) -> None:
        mensaje = self.requerido(datos, "mensaje")
        with estado.bloqueo:
            respuesta = estado.obtener_agente().consultar(mensaje)
        self.responder_json({"respuesta": respuesta})

    def guardar(self, datos: dict[str, Any]) -> None:
        nombre = self.requerido(datos, "nombre")
        agente = estado.obtener_agente()
        if not agente.ultimo_resultado:
            raise ValueError("Todavía no existe un resultado para guardar.")
        ruta = guardar_resultado(agente.ultimo_resultado, nombre)
        self.responder_json({"ruta": str(ruta.relative_to(RAIZ))})

    @staticmethod
    def mensaje_error(error: Exception) -> str:
        if type(error).__name__ == "APIConnectionError":
            return "No fue posible conectar con LM Studio. Comprueba el servidor local."
        return str(error) or "Ocurrió un error inesperado."


def main() -> None:
    servidor = ThreadingHTTPServer((HOST, PORT), ManejadorWeb)
    print(f"Interfaz disponible en http://{HOST}:{PORT}")
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor web detenido.")
    finally:
        servidor.server_close()


if __name__ == "__main__":
    main()
