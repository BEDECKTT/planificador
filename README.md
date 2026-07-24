# Agente local de planificación de proyectos informáticos

Aplicación de consola en Python que analiza proyectos informáticos mediante un modelo
ejecutado localmente en LM Studio. Conserva la conversación mientras el programa está
activo y permite leer proyectos y guardar resultados en archivos de texto.

## Requisitos

- Python 3.10 o superior.
- LM Studio con un modelo de instrucciones cuantizado cargado.
- Servidor local de LM Studio activo en el puerto `1234`.
- Dependencias incluidas en `requirements.txt`.

Un modelo pequeño o mediano cuantizado (por ejemplo, entre 3B y 8B parámetros, según
la RAM disponible) suele ofrecer un buen equilibrio entre calidad y velocidad. En el
reporte se debe escribir el nombre y la cuantización realmente usados.

## Instalación

1. Abra LM Studio, descargue y cargue un modelo de instrucciones.
2. En **Developer**, inicie el servidor y confirme `http://localhost:1234`.
   Mantenga desactivada la opción **Serve on Local Network**.
3. Abra una terminal en esta carpeta y ejecute:

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
Copy-Item .env.example .env
```

En Linux o macOS, la activación es `source venv/bin/activate` y la copia puede hacerse
con `cp .env.example .env`.

4. Consulte en LM Studio el identificador exacto del modelo y edite `.env`:

```env
LM_STUDIO_BASE_URL=http://localhost:1234/v1
LM_STUDIO_API_KEY=lm-studio
LM_STUDIO_MODEL=identificador-exacto-del-modelo
```

5. Ejecute:

```powershell
python app.py
```

### Interfaz web

Con el entorno virtual activo y LM Studio ejecutándose, inicie el servidor web:

```powershell
python web_app.py
```

Abra `http://127.0.0.1:8000` en el navegador. La interfaz permite crear análisis,
hacer preguntas de seguimiento con memoria, reiniciar la conversación y guardar el
último resultado. El servidor se limita a `127.0.0.1`, por lo que no queda expuesto a
otros equipos de la red.

## Uso

La opción 1 solicita nombre, objetivo, duración, recursos, restricciones y entregables.
El agente devuelve resumen ejecutivo, actividades, fases, riesgos, mitigaciones,
prioridades y próxima acción. La opción 2 permite preguntas de seguimiento usando la
memoria. La opción 3 guarda la última respuesta en `resultados/`; la opción 4 lee
archivos `.txt` de `datos/` o `resultados/`.

Puede usar `datos/ejemplo_proyecto.txt` para la prueba mínima. El archivo
`resultados/ejemplo_resultado.txt` solo ilustra el formato; debe guardar también el
resultado real producido por el modelo.

## Arquitectura y puertos

```text
Usuario -> app.py -> Agente + memoria -> API LM Studio -> Modelo local
                         |                    localhost:1234/v1
                         +-> datos/ y resultados/
```

| Componente | Dirección | Puerto | Función |
|---|---|---:|---|
| LM Studio | localhost | 1234 | Servidor local del modelo |
| API compatible | localhost:1234/v1 | 1234 | Comunicación con el modelo |
| Aplicación Python | Local | No aplica | Interfaz de consola |

## Errores comunes

- **No fue posible conectar:** abra LM Studio, cargue el modelo, inicie el servidor y
  confirme el puerto 1234.
- **Modelo no encontrado:** copie en `LM_STUDIO_MODEL` el identificador exacto mostrado
  por LM Studio.
- **Módulo no encontrado:** active el entorno e instale `requirements.txt`.
- **Archivo no encontrado:** use un archivo `.txt` existente en `datos/` o
  `resultados/`; el menú muestra los disponibles.
- **Respuesta lenta o falta de memoria:** cierre otras aplicaciones o use una
  cuantización/modelo menor.

## Pruebas

Sin requerir un servidor activo:

```powershell
python -m unittest discover -s tests -v
```

La conexión real debe comprobarse además con LM Studio activo y apagado, documentando
ambos resultados y agregando capturas reales en `evidencias/`.

## Reporte y entrega

`reporte/reporte_implementacion.md` contiene un borrador completo con marcadores para
datos personales, características reales del equipo, evidencias y resultados. Complete
los marcadores y expórtelo a `reporte/reporte_implementacion.pdf` desde Word, LibreOffice
o un editor Markdown. No se incluye un PDF ficticio porque las evidencias y mediciones
deben corresponder al equipo donde se ejecutó LM Studio.

Antes de crear `AgenteIA_NumeroCuenta_NombreApellido.zip`, elimine `venv/`, `.venv/`,
`__pycache__/`, `.env` y cualquier archivo temporal. No incluya el modelo descargado.

## Autor

**[Nombre completo del estudiante] — [Número de cuenta]**
