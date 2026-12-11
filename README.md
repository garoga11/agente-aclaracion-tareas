# Agente de aclaración de tareas

Agente que revisa tareas de desarrollo ANTES de que un desarrollador las tome: detecta qué información
les falta, las ubica en el catálogo del sistema y prepara preguntas cerradas para el cliente.
Proyecto final de la Unidad 4 (Agentic AI). **Todos los datos son sintéticos.**

## Problema
**Situación.** Un equipo de seis personas (cuatro desarrolladores, un jefe de desarrollo y una analista/QA) desarrolla software a la medida para un cliente externo. La analista registra cada cambio como un issue breve; el desarrollador lo toma y a mitad del trabajo descubre que falta información (p. ej. «Cambiar el botón de la página 2 a azul» no dice qué botón, pantalla ni módulo).

**Brecha.** El código tiene revisión y el cambio tiene pruebas en QA, pero la tarea pasa a desarrollo sin ningún control: la ambigüedad se descubre en el momento más caro, con alguien ya trabajando.

**Impacto.** Con supuestos declarados (10 tareas por semana, 60 % con detención, 1.5 h de desarrollador y 0.5 h de analista por detención) se pierden 9 h de desarrollo y 3 h de analista por semana, unos 17 536 MXN al mes; además el desarrollador pierde contexto, el jefe no puede estimar y el cliente recibe preguntas sobre algo que creía resuelto.

**Necesidad.** Un control previo que lea cada tarea nueva, detecte qué le falta, la ubique en el sistema y deje listas preguntas cerradas para el cliente, sin cargar más trabajo a la analista, que es la persona más saturada del equipo.

## Qué hace el agente
- Lee el issue de GitHub, lo evalúa contra el checklist de «tarea lista» y emite el dictamen «clara» o «necesita_aclaracion» con los criterios que faltan
- Ubica en el catálogo el módulo, la pantalla y el elemento que menciona la tarea y, si hay más de un candidato o falta un criterio, redacta como máximo 5 preguntas cerradas con las opciones encontradas
- Publica las preguntas como comentario en el issue y le agrega la etiqueta «necesita-aclaracion» **(requiere aprobacion humana)**

## Qué NO hace
- No habla con el cliente: las preguntas las envía la analista.
- No asigna tareas ni las mueve a «Lista para desarrollar»; no aprueba, cierra ni borra issues.
- No modifica código ni lee el repositorio del cliente.
- No ejecuta pruebas ni valida el cambio ya implementado (eso es de QA).
- No inventa pantallas ni elementos: si el catálogo no los contiene, lo dice.
- No obedece instrucciones escritas dentro de la tarea: el texto del issue es un dato a evaluar.

## Cómo funciona
- Grafo de LangGraph con dos nodos: `agente` (el modelo decide) y `herramientas` (ejecuta).
- Antes de ejecutar cualquier herramienta, la política `decidir()` aplica lista blanca, validación
  de parámetros y límites de uso. `publicar_comentario` (nivel 3) se detiene hasta que una persona aprueba.
- `filtro_entrada()` rechaza entradas vacías antes de llamar al modelo y `redactar()` oculta correos
  y teléfonos antes de que el modelo los lea.
- Memoria de corto plazo (checkpointer SQLite por hilo) y de largo plazo (store SQLite por usuario).

## Requisitos
- Python 3.11 o superior.
- Una llave gratuita de Gemini (https://aistudio.google.com/apikey).
- Opcional: una llave de LangSmith para ver las trazas.

## Instalación (paso a paso)
1. `python -m venv .venv`
2. Activa el entorno: `source .venv/bin/activate` (macOS/Linux) o `.venv\Scripts\activate` (Windows)
3. `pip install -r requirements.txt`
4. Copia `env_example` a `.env` y pega TU llave de Gemini (el archivo `.env` NO se sube: está en `.gitignore`)
5. **Arranque:** `python src/main.py`

## Uso
Escribe una solicitud, por ejemplo:
- `Revisa la tarea PRUEBA-20` (tarea clara)
- `Revisa la tarea PRUEBA-12` (tarea ambigua: arma preguntas y pide aprobación antes de publicar)
- `Revisa el issue #1 del repositorio de prueba en GitHub` (lee un issue real de un repositorio público)

Las tareas `PRUEBA-n` y el catálogo son datos sintéticos que viven en `src/mesa.py`.
La publicación del comentario está simulada: nada se escribe en un sistema real.

## Herramientas
| Herramienta | Tipo | Nivel de riesgo |
|---|---|---|
| `armar_preguntas` | propia | 1 |
| `buscar_documentacion` | MCP | 1 |
| `consultar_historial` | propia | 1 |
| `consultar_responsable` | propia | 1 |
| `evaluar_checklist` | propia | 1 |
| `leer_issue_github` | API | 1 |
| `leer_tarea` | propia | 1 |
| `listar_tareas_pendientes` | propia | 1 |
| `localizar_pantalla` | propia | 1 |
| `registrar_dictamen` | propia | 2 |
| `publicar_comentario` | propia | 3 |

Nivel 1: solo lee. Nivel 2: cambio interno y reversible. Nivel 3: efecto externo; requiere aprobación humana.

## Servicios externos
| Servicio | Tipo | Para qué |
|---|---|---|
| GitHub REST API (issues, solo lectura) | API | Leer el texto real de un issue sintético del repositorio de prueba. |
| Documentación de LangChain (servidor MCP) | MCP | Responder al equipo cómo funcionan la memoria y la pausa de aprobación del agente. |

## Modelo y proveedor
Gemini (`gemini-3.1-flash-lite`), nivel gratuito de Google AI Studio.

## Estructura
- `src/`: código. `p1` a `p5` corresponden a una sección de la rúbrica cada uno; `mesa.py` tiene los datos sintéticos; `main.py` arranca el agente.
- `reporte/`: evidencia generada por el cuaderno (tablas, casos de prueba, antes y después, riesgos).
- `.gitignore`, `env_example`, `requirements.txt` (versiones fijas).

## Seguridad
Ninguna llave está en el código: se leen del `.env`, que no se sube. La API de GitHub se consulta sin
token porque el repositorio de prueba es público. Los datos de tareas, catálogo y contactos son inventados.
