$plan = @'
# HARDWARE_PLAN · Agente de aclaración de tareas (versión local)

## Equipo
| Componente | Valor |
|---|---|
| CPU | 12th Gen Intel Core i7-12700H · 14 núcleos (6P + 8E) · 20 hilos · 2.30 GHz base |
| GPU 0 | Intel Iris Xe Graphics (integrada, memoria compartida) → **dispositivo usado** |
| GPU 1 | NVIDIA GeForce RTX → no se usa: el plugin de GPU de OpenVINO está pensado para GPU de Intel |
| NPU | No tiene |
| RAM | 32 GB (31.7 GB utilizables) · ~13 GB libres en uso normal |

## Modelo
- **Qwen2.5-7B-Instruct** (Apache 2.0): soporta llamadas a herramientas y funciona en español.
- Conversión a OpenVINO IR con compresión de pesos **INT4**:
  `optimum-cli export openvino --model Qwen/Qwen2.5-7B-Instruct --weight-format int4 models\qwen7b-int4`
- Tamaño: original [__] GB → INT4 [__] GB.
- Entorno de conversión separado (`.venv-convert`, ver `requirements-convert.txt`): `torch==2.8.0+cpu`, `openvino==2026.1.*`.

## Runtime
- **OVMS 2026.1 (servido)**, no OpenVINO GenAI incrustado: el agente en LangGraph necesita llamadas a
  herramientas en formato OpenAI (`/v3/chat/completions`, parser `hermes3`). Solo cambió `crear_llm()`.
- Enlazado a `127.0.0.1:8000`. Configuración en `models\qwen7b-int4\graph.pbtxt` (`device: "GPU"`).

## Memoria
| Concepto | Estimación |
|---|---|
| Pesos INT4 | ~4.5 GB |
| Caché del contexto | ~0.5 GB |
| Runtime OVMS | ~1 GB |
| Python + agente | ~0.5 GB |
| **Total estimado** | **~6.5 GB** |
| **Medido con el modelo cargado** | **[__] GB** |

Cabe con margen en ~13 GB libres. **Opción en la nube** (equipos con poca memoria):
`MODELO_PROVEEDOR=gemini` en `.env`; queda implementada pero apagada en `crear_llm()`. En ese caso la
arquitectura pasa a ser híbrida para la inferencia.

## Rendimiento medido
- Respuesta corta: 1.23 s.
- 9 casos × 2 repeticiones en GPU: 164.4 s en total, **9.1 s por corrida** (requisito: < 60 s).
- Comportamiento: 5/9 casos pasan (ver sección 2.7 del reporte).

## Limitación
El modelo local es rápido pero menos confiable que Gemini para encadenar más de tres herramientas
(PRUEBA-12, PRUEBA-20 y PRUEBA-24 se cortan después de `evaluar_checklist`).
'@
[System.IO.File]::WriteAllText("$PWD\HARDWARE_PLAN.md", $plan, (New-Object System.Text.UTF8Encoding $false))