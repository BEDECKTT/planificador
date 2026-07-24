# Implementación de un agente local de planificación de proyectos informáticos

## Portada

- Universidad: **[COMPLETAR]**
- Facultad o centro regional: **[COMPLETAR]**
- Asignatura: **[COMPLETAR]**
- Actividad: Implementación local de un agente de inteligencia artificial
- Estudiante: **[COMPLETAR]**
- Número de cuenta: **[COMPLETAR]**
- Sección: **[COMPLETAR]**
- Docente: **[COMPLETAR]**
- Fecha de entrega: **[COMPLETAR]**

## 1. Introducción

Un modelo de lenguaje local se ejecuta en el equipo del usuario, sin enviar las
consultas a un servicio externo. LM Studio facilita la descarga y carga de modelos y
ofrece una API local compatible con clientes OpenAI. Se desarrolló un agente de consola
que convierte la información inicial de un proyecto informático en fases, actividades,
riesgos, recomendaciones, prioridades y próximos pasos. La solución busca apoyar una
planificación inicial ordenada conservando el control local de los datos.

## 2. Objetivo

Implementar y probar un agente en Python conectado a un modelo local mediante LM Studio,
con instrucción especializada, memoria conversacional y herramientas para leer y guardar
archivos de proyecto.

## 3. Requisitos utilizados

| Elemento | Valor real |
|---|---|
| Sistema operativo | **[COMPLETAR]** |
| Python | **[COMPLETAR]** |
| LM Studio | **[COMPLETAR]** |
| Modelo | **[COMPLETAR]** |
| Cuantización | **[COMPLETAR]** |
| Memoria RAM | **[COMPLETAR]** |
| Procesador | **[COMPLETAR]** |
| Dependencias | openai, python-dotenv |

El modelo fue seleccionado por **[explicar equilibrio real entre capacidad del equipo,
velocidad, memoria y calidad]**.

## 4. Arquitectura de la solución

```text
Usuario -> Aplicación Python -> Agente -> LM Studio -> Modelo local
                                  |
                     memoria + herramientas de archivos
```

`app.py` gestiona el menú y los errores; `agente.py` contiene la instrucción, historial
y llamada al modelo; `configuracion.py` carga las variables; `herramientas.py` restringe
la lectura y escritura a las carpetas previstas.

## 5. Proceso de implementación

1. Se instaló LM Studio y se descargó **[MODELO REAL]**.
2. Se cargó el modelo y se inició el servidor desde Developer.
3. Se configuró la API en `http://localhost:1234/v1`, solo para el equipo local.
4. Se creó un entorno virtual con Python y se instalaron las dependencias.
5. Se implementó una instrucción profesional que evita inventar información.
6. Se agregó memoria mediante una lista de mensajes durante la ejecución.
7. Se implementaron lectura validada y guardado con fecha y hora.
8. Se probaron la conexión, el análisis completo y el manejo del servidor apagado.

## 6. Puertos y servicios

| Componente | Dirección | Puerto | Función |
|---|---|---:|---|
| LM Studio | localhost | 1234 | Servidor local del modelo |
| Aplicación Python | Local | No aplica | Interfaz de consola |
| API compatible | localhost:1234/v1 | 1234 | Comunicación con el modelo |

## 7. Evidencias

Insertar capturas reales y una descripción breve:

1. **[Modelo descargado y cargado]**
2. **[Servidor iniciado y puerto 1234]**
3. **[Código ejecutándose y pregunta enviada]**
4. **[Respuesta producida]**
5. **[Archivo guardado en resultados]**

## 8. Pruebas realizadas

| Prueba | Entrada | Resultado esperado | Resultado obtenido |
|---|---|---|---|
| Conexión | Servidor activo | Conexión exitosa | **[COMPLETAR]** |
| Proyecto completo | Datos de inventario | Plan con todas las secciones | **[COMPLETAR]** |
| Servidor apagado | Sin conexión | Mensaje comprensible | **[COMPLETAR]** |

Las pruebas unitarias adicionales verificaron memoria, rechazo de respuestas vacías,
normalización de nombres y lectura/guardado de texto. **[Agregar fecha y resultado]**.

## 9. Dificultades encontradas

**[Describir problemas reales y su solución. No presentar como reales los ejemplos que
no ocurrieron: falta de RAM, lentitud, puerto ocupado, modelo incorrecto o dependencias.]**

## 10. Conclusiones

1. La ejecución local es viable cuando el tamaño y cuantización del modelo se ajustan a
   la memoria y capacidad de procesamiento disponibles.
2. LM Studio simplifica el uso local mediante una API conocida, aunque el rendimiento
   depende del hardware y del modelo seleccionado.
3. El agente organiza rápidamente una planificación inicial y hace visibles los datos
   faltantes, pero sus propuestas requieren validación humana.
4. La arquitectura local aporta privacidad y control porque las consultas permanecen
   en el equipo mientras la opción de red local esté desactivada.

> Antes de exportar a PDF: complete todos los marcadores, inserte evidencias reales,
> revise que el documento tenga entre 4 y 7 páginas sin portada y elimine esta nota.
