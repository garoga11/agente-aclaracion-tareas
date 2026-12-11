"""Arranque del Agente de aclaracion de tareas:  python src/main.py"""
import os, sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from dotenv import load_dotenv
load_dotenv(AQUI.parent / ".env")            # llaves y configuracion desde .env (NO se sube a GitHub)
if not os.environ.get("GEMINI_API_KEY"):
    sys.exit("Falta GEMINI_API_KEY: copia env_example a .env y pega TU llave de Gemini.")

import motor
import p2_diseno as p2, p3_herramientas as p3, p5_controles as p5

checkpointer, store = motor.crear_memoria(p2.PERSISTENTE, ruta=str(AQUI.parent / "memoria_agente.db"))
agente = motor.construir_agente(p3.HERRAMIENTAS, p3.TIER, p2.PROMPT, max_mensajes=p2.MAX_MENSAJES,
                                decidir=p5.decidir, redactar=p5.redactar, filtro_entrada=p5.filtro_entrada,
                                checkpointer=checkpointer, store=store)
print("Agente de aclaracion de tareas listo. Ejemplo: Revisa la tarea PRUEBA-12")
usuario = input("Tu nombre de usuario (para la memoria de largo plazo) [analista]: ").strip() or "analista"
motor.conversacion_interactiva(agente, usuario=usuario, hilo=f"{usuario}-sesion")
