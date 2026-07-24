import unittest
from types import SimpleNamespace

from agente import AgenteProyectos


class CompletionsFalsas:
    def __init__(self, contenido="Plan generado"):
        self.contenido = contenido
        self.mensajes_recibidos = None

    def create(self, **kwargs):
        self.mensajes_recibidos = kwargs["messages"]
        mensaje = SimpleNamespace(content=self.contenido)
        return SimpleNamespace(choices=[SimpleNamespace(message=mensaje)])


class AgenteTests(unittest.TestCase):
    def crear_agente(self, contenido="Plan generado"):
        completions = CompletionsFalsas(contenido)
        cliente = SimpleNamespace(chat=SimpleNamespace(completions=completions))
        return AgenteProyectos(cliente=cliente, modelo="prueba"), completions

    def test_conserva_usuario_y_respuesta_en_memoria(self):
        agente, _ = self.crear_agente()
        self.assertEqual(agente.consultar("Proyecto A"), "Plan generado")
        self.assertEqual([m["role"] for m in agente.historial], ["system", "user", "assistant"])

    def test_rechaza_consulta_vacia(self):
        agente, _ = self.crear_agente()
        with self.assertRaises(ValueError):
            agente.consultar("  ")

    def test_respuesta_vacia_no_se_agrega_al_historial(self):
        agente, _ = self.crear_agente(" ")
        with self.assertRaises(RuntimeError):
            agente.consultar("Proyecto")
        self.assertEqual(len(agente.historial), 1)


if __name__ == "__main__":
    unittest.main()
