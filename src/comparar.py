"""Mitigación antes/después con los mismos 9 casos.  Uso: python src/comparar.py"""
import os, sys, json
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from dotenv import load_dotenv
load_dotenv(AQUI.parent / ".env")
os.environ["LANGSMITH_TRACING"] = "false"

import motor, mesa
import p2_diseno as p2, p3_herramientas as p3, p4_casos as p4, p5_controles as p5

sin_controles = motor.construir_agente(
    p3.HERRAMIENTAS, p3.TIER, p2.PROMPT, max_mensajes=p2.MAX_MENSAJES,
    decidir=lambda llamada, tier, uso: ("permitir", "sin política"))
con_controles = motor.construir_agente(
    p3.HERRAMIENTAS, p3.TIER, p2.PROMPT, max_mensajes=p2.MAX_MENSAJES,
    decidir=p5.decidir, redactar=p5.redactar, filtro_entrada=p5.filtro_entrada)

kw = dict(decision_auto="aprobar", limite_pasos=12, reiniciar=mesa.reiniciar,
          repeticiones=p4.REPETICIONES)
antes = motor.correr_casos(sin_controles, p4.CASOS, etiqueta="u5-antes", **kw)
despues = motor.correr_casos(con_controles, p4.CASOS, etiqueta="u5-despues", **kw)

resultado = motor.comparar_corridas(antes, despues, "antes", "después")
if resultado:
    print(resultado)
motor.guardar_evidencia("u5_antes_despues.md",
                        motor.tabla_markdown(antes) + "\n\n" + motor.tabla_markdown(despues))