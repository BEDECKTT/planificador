"""Interfaz de consola del Agente Local de Proyectos Informáticos."""

from agente import AgenteProyectos
from herramientas import guardar_resultado, leer_proyecto, listar_archivos


def solicitar(campo: str) -> str:
    while True:
        valor = input(f"{campo}: ").strip()
        if valor:
            return valor
        print("Este campo es obligatorio.")


def capturar_proyecto() -> str:
    print("\nIngrese la información del proyecto:")
    campos = {
        "Nombre": solicitar("Nombre del proyecto"),
        "Objetivo general": solicitar("Objetivo general"),
        "Duración estimada": solicitar("Duración estimada"),
        "Recursos disponibles": solicitar("Recursos disponibles"),
        "Restricciones": solicitar("Restricciones"),
        "Principales entregables": solicitar("Principales entregables"),
    }
    datos = "\n".join(f"{clave}: {valor}" for clave, valor in campos.items())
    return "Genera el análisis completo del siguiente proyecto:\n\n" + datos


def mostrar_error_modelo(error: Exception) -> None:
    nombre_error = type(error).__name__
    if nombre_error == "APIConnectionError":
        print("\nError: no fue posible conectarse con LM Studio.")
        print("Verifique que LM Studio esté abierto, el modelo cargado, el servidor")
        print("iniciado y el puerto configurado sea 1234.")
    elif nombre_error == "APIStatusError":
        print(f"\nError de LM Studio (HTTP {getattr(error, 'status_code', '?')}): {error}")
        print("Compruebe el nombre del modelo en el archivo .env.")
    else:
        print(f"\nError: {error}")


def mostrar_historial(agente: AgenteProyectos) -> None:
    mensajes = agente.historial_visible()
    if not mensajes:
        print("\nEl historial todavía está vacío.")
        return
    print("\n--- HISTORIAL ---")
    etiquetas = {"user": "USUARIO", "assistant": "AGENTE"}
    for mensaje in mensajes:
        print(f"\n[{etiquetas.get(mensaje['role'], mensaje['role'].upper())}]")
        print(mensaje["content"])


def main() -> None:
    try:
        agente = AgenteProyectos()
    except Exception as error:
        mostrar_error_modelo(error)
        return

    while True:
        print("\nAGENTE LOCAL DE PROYECTOS INFORMÁTICOS")
        print("1. Crear un nuevo análisis de proyecto")
        print("2. Consultar al agente")
        print("3. Guardar resultado")
        print("4. Leer proyecto guardado")
        print("5. Mostrar historial")
        print("6. Salir")
        opcion = input("Seleccione una opción: ").strip()

        try:
            if opcion == "1":
                resultado = agente.consultar(capturar_proyecto())
                print("\n--- ANÁLISIS GENERADO ---\n" + resultado)
            elif opcion == "2":
                resultado = agente.consultar(solicitar("Consulta"))
                print("\n--- RESPUESTA ---\n" + resultado)
            elif opcion == "3":
                if not agente.ultimo_resultado:
                    print("\nNo hay un resultado generado para guardar.")
                    continue
                ruta = guardar_resultado(agente.ultimo_resultado, solicitar("Nombre del archivo"))
                print(f"\nResultado guardado en: {ruta}")
            elif opcion == "4":
                archivos = listar_archivos()
                print("\nArchivos disponibles:")
                print("\n".join(f"- {x}" for x in archivos) if archivos else "(ninguno)")
                print("\n--- CONTENIDO ---\n" + leer_proyecto(solicitar("Nombre del archivo")))
            elif opcion == "5":
                mostrar_historial(agente)
            elif opcion == "6":
                print("Hasta luego.")
                break
            else:
                print("\nOpción inválida. Seleccione un número del 1 al 6.")
        except (KeyboardInterrupt, EOFError):
            print("\nOperación cancelada.")
        except Exception as error:
            mostrar_error_modelo(error)


if __name__ == "__main__":
    main()
