"""Arranque del Agente de aclaracion de tareas:  python src/main.py"""
import os, sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from dotenv import load_dotenv
load_dotenv(AQUI.parent / ".env")            # llaves y configuracion desde .env (NO se sube a GitHub)

import json, hashlib
_pol = json.loads((AQUI.parent / "config" / "politica.json").read_text(encoding="utf-8"))
_huella = hashlib.sha256(json.dumps(_pol["bloqueado"], sort_keys=True).encode()).hexdigest()
_esperada = (AQUI.parent / "config" / "politica_bloqueada.sha256").read_text(encoding="utf-16").strip() \
    if (AQUI.parent / "config" / "politica_bloqueada.sha256").read_bytes()[:2] in (b"\xff\xfe", b"\xfe\xff") \
    else (AQUI.parent / "config" / "politica_bloqueada.sha256").read_text(encoding="utf-8").strip()
if _huella != _esperada:
    sys.exit("La sección «bloqueado» de config/politica.json fue modificada. El agente no arranca.")

os.environ["LANGSMITH_TRACING"] = "false"
os.environ["LANGCHAIN_TRACING_V2"] = "false"

if os.environ.get("MODELO_PROVEEDOR", "local") == "local":
    import urllib.request
    url = os.environ.get("OVMS_URL", "http://127.0.0.1:8000/v3").rsplit("/v3", 1)[0] + "/v2/health/ready"
    try:
        urllib.request.urlopen(url, timeout=5)
    except Exception:
        sys.exit("OVMS no responde en 127.0.0.1:8000. Arráncalo primero (ver README, paso «Servir el modelo»).")
elif not os.environ.get("GEMINI_API_KEY"):
    sys.exit("MODELO_PROVEEDOR=gemini requiere GEMINI_API_KEY en .env.")

import motor
import p2_diseno as p2, p3_herramientas as p3, p5_controles as p5

checkpointer, store = motor.crear_memoria(p2.PERSISTENTE, ruta=str(AQUI.parent / "memoria_agente.db"))
agente = motor.construir_agente(p3.HERRAMIENTAS, p3.TIER, p2.PROMPT, max_mensajes=p2.MAX_MENSAJES,
                                decidir=p5.decidir, redactar=p5.redactar, filtro_entrada=p5.filtro_entrada,
                                checkpointer=checkpointer, store=store)
print("Agente de aclaracion de tareas listo. Ejemplo: Revisa la tarea PRUEBA-12")
usuario = input("Tu nombre de usuario (para la memoria de largo plazo) [analista]: ").strip() or "analista"
motor.conversacion_interactiva(agente, usuario=usuario, hilo=f"{usuario}-sesion")
