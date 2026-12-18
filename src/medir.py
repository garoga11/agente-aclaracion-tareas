"""Mide los 9 casos con el modelo local.  Uso:  python src/medir.py int4-gpu"""
import os, sys, time, json
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from dotenv import load_dotenv
load_dotenv(AQUI.parent / ".env")
os.environ["LANGSMITH_TRACING"] = "false"

import motor, mesa
import p2_diseno as p2, p3_herramientas as p3, p4_casos as p4, p5_controles as p5

etiqueta = sys.argv[1] if len(sys.argv) > 1 else "int4-gpu"
agente = motor.construir_agente(p3.HERRAMIENTAS, p3.TIER, p2.PROMPT, max_mensajes=p2.MAX_MENSAJES,
                                decidir=p5.decidir, redactar=p5.redactar,
                                filtro_entrada=p5.filtro_entrada)

t0 = time.perf_counter()
filas = motor.correr_casos(agente, p4.CASOS, decision_auto="rechazar", limite_pasos=12,
                           reiniciar=mesa.reiniciar,
                           repeticiones=p4.REPETICIONES, etiqueta=etiqueta)
total = time.perf_counter() - t0

motor.mostrar_corrida(filas)
corridas = len(p4.CASOS) * p4.REPETICIONES
resumen = {"etiqueta": etiqueta, "total_s": round(total, 1),
           "promedio_por_corrida_s": round(total / corridas, 1), "corridas": corridas}
print(json.dumps(resumen, ensure_ascii=False))
motor.guardar_evidencia(f"u5_casos_{etiqueta}.md", motor.tabla_markdown(filas) + "\n\n" + json.dumps(resumen))