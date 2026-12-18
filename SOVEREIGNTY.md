$sov = @'
# Revisión de soberanía · Agente de aclaración de tareas (versión local)

## Qué es local (10 de 13 componentes)
Modelo Qwen2.5-7B INT4, runtime OVMS en 127.0.0.1, grafo LangGraph, datos sintéticos (mesa.py),
catálogo, checklist, historial, memoria SQLite, guardrails y log de auditoría.

## Qué no es local y por qué se acepta
| Componente | Qué sale | Por qué se acepta |
|---|---|---|
| API de GitHub | Número de issue de un repo de prueba | Solo lectura; no es necesaria para la tarea principal |
| MCP docs.langchain.com | Preguntas técnicas sobre LangGraph | Solo lectura; sin datos de tareas ni del cliente |
| Hugging Face / PyPI | Peticiones de descarga | Solo en la instalación; versiones fijas y SBOM |

## Evidencia
- Puerto del modelo en 127.0.0.1:8000 (netstat y log de OVMS).
- Tarea principal (PRUEBA-25) completada sin red: Wi-Fi y Ethernet apagados.
- Guardia de salida: permite 2 dominios externos y bloquea el resto.
- Mitigación: [__]/9 sin controles -> [__]/9 con controles, en los mismos 9 casos.
- Comportamiento con el modelo local: 5/9 casos pasan, estables en 2 repeticiones.
- SBOM: sbom.json. Hash del paquete: agente-local-v1.zip.sha256.
- Hash SHA-256 del modelo (openvino_model.bin): [__].

## Política (config/politica.json)
- **Bloqueado** (protegido con huella SHA-256; si cambia, el agente no arranca): aprobación humana
  para publicar_comentario, redacción de correos y teléfonos, modelo solo en 127.0.0.1, dominios permitidos.
- **Ajustable**: límites por herramienta, límite de pasos, máximo de preguntas por comentario.

## Decisión de liberación
**Liberación condicionada: aprobado solo para piloto interno con datos sintéticos. No aprobado para producción.**

Motivos:
1. Solo 5/9 casos pasan; el caso más representativo (PRUEBA-12) falla de forma estable.
2. La publicación en Jira es simulada; no se ha probado contra el sistema real.
3. No se probó el acceso al puerto 8000 desde otro equipo ni la telemetría de las librerías.

Condiciones para pasar a producción: al menos 8/9 casos estables, prueba contra un proyecto real
de Jira con permisos de solo comentario y un firewall de salida para el proceso de Python.
'@
[System.IO.File]::WriteAllText("$PWD\SOVEREIGNTY.md", $sov, (New-Object System.Text.UTF8Encoding $false))git status