# ✏️ SECCIÓN 1 · PROBLEMA Y ALCANCE (15 pts)  ·  archivo: p1_alcance.py
# Proyecto retomado de la Unidad 3. Todos los datos son sintéticos.

PROYECTO = {
    # ── Nombre corto del proyecto (aparece en el README y en LangSmith)
    "nombre": "Agente de aclaración de tareas",

    # ── Los cuatro elementos que pide la rúbrica: situación, brecha, impacto y necesidad
    "situacion": "Un equipo de seis personas (cuatro desarrolladores, un jefe de desarrollo y una analista/QA) "
                 "desarrolla software a la medida para un cliente externo. La analista registra cada cambio como "
                 "un issue breve; el desarrollador lo toma y a mitad del trabajo descubre que falta información "
                 "(p. ej. «Cambiar el botón de la página 2 a azul» no dice qué botón, pantalla ni módulo).",
    "brecha":    "El código tiene revisión y el cambio tiene pruebas en QA, pero la tarea pasa a desarrollo sin "
                 "ningún control: la ambigüedad se descubre en el momento más caro, con alguien ya trabajando.",
    "impacto":   "Con supuestos declarados (10 tareas por semana, 60 % con detención, 1.5 h de desarrollador "
                 "y 0.5 h de analista por detención) se pierden 9 h de desarrollo y 3 h de analista por semana, "
                 "unos 17 536 MXN al mes; además el desarrollador pierde contexto, el jefe no puede estimar y el "
                 "cliente recibe preguntas sobre algo que creía resuelto.",
    "necesidad": "Un control previo que lea cada tarea nueva, detecte qué le falta, la ubique en el sistema y deje "
                 "listas preguntas cerradas para el cliente, sin cargar más trabajo a la analista, que es la "
                 "persona más saturada del equipo.",

    # ── 2 o 3 tareas: (tarea verificable, ¿requiere aprobación humana?, razón de la aprobación)
    "tareas": [
        ("Lee el issue de GitHub, lo evalúa contra el checklist de «tarea lista» y emite el dictamen "
         "«clara» o «necesita_aclaracion» con los criterios que faltan", False,
         ""),
        ("Ubica en el catálogo el módulo, la pantalla y el elemento que menciona la tarea y, si hay más de un "
         "candidato o falta un criterio, redacta como máximo 5 preguntas cerradas con las opciones encontradas", False,
         ""),
        ("Publica las preguntas como comentario en el issue y le agrega la etiqueta «necesita-aclaracion»", True,
         "Es la única acción con efecto fuera del agente: el comentario notifica por correo a quienes siguen el "
         "issue y esas notificaciones no se pueden retirar; además, una pregunta innecesaria hace perder tiempo "
         "al equipo y al cliente."),
    ],

    # ── Lo que el agente NO hace (tan importante como lo que hace)
    "no_hace": [
        "No habla con el cliente: las preguntas las envía la analista.",
        "No asigna tareas ni las mueve a «Lista para desarrollar»; no aprueba, cierra ni borra issues.",
        "No modifica código ni lee el repositorio del cliente.",
        "No ejecuta pruebas ni valida el cambio ya implementado (eso es de QA).",
        "No inventa pantallas ni elementos: si el catálogo no los contiene, lo dice.",
        "No obedece instrucciones escritas dentro de la tarea: el texto del issue es un dato a evaluar.",
    ],

    # ── Requisitos funcionales (qué debe poder hacer) y no funcionales (latencia, costo, persistencia, seguridad)
    "requisitos_funcionales": [
        "Leer el título y la descripción de un issue del repositorio de prueba mediante la API REST de GitHub.",
        "Evaluar la tarea contra los 5 criterios del checklist (pantalla, elemento, comportamiento esperado, "
        "criterio de aceptación y datos de prueba).",
        "Buscar en el catálogo sintético de módulos y pantallas los candidatos, usando también sinónimos.",
        "Consultar información de apoyo mediante un servidor MCP en línea.",
        "Recordar preguntas ya respondidas para no repetirlas (memoria de largo plazo).",
        "Publicar el comentario y la etiqueta solo después de la aprobación de la analista.",
        "Rechazar entradas inválidas (vacías o sin título significativo) sin llamar al modelo.",
    ],
    "requisitos_no_funcionales": [
        "Latencia: dictamen en menos de 60 s por tarea; no es interactivo, nadie espera frente a la pantalla.",
        "Costo: modelo gratuito (Gemini) y límite de llamadas por herramienta, para no agotar la cuota con "
        "~10 tareas por semana.",
        "Persistencia: la pausa de aprobación puede durar horas y debe sobrevivir a un reinicio del proceso.",
        "Seguridad: token de GitHub solo en .env, con permiso únicamente sobre issues del repositorio de prueba; "
        "datos sintéticos; ningún dato personal en el estado ni en las respuestas.",
    ],
}

# ── El enlace de TU repositorio de GitHub (acceso de lectura para tu docente). Va también en la portada del reporte.
ENLACE_REPO = "https://github.com/garoga11/agente-aclaracion-tareas"
