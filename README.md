# coe-ev-evaluador
Repo con las soluciones o preguntas relacionadas a cada una de las evaluaciones que se realizan en los distintos repositorios

## Contenido del evaluador


Contiene respuestas, errores plantados y la rúbrica. No se comparte con candidatos.

## Contenido

- `validacion/check_entrega.py`: validaciones automáticas. Ejecutar en una notebook de Databricks después de que el candidato corra 02 y 03.
- `errores_plantados.md`: errores intencionales en el starter. Deben detectarse y explicarse.
- `respuestas_esperadas.md`: respuestas de referencia para la sección de preguntas.
- `rubrica.md`: criterios, pesos y descriptores 1 a 4.

## Antes de cada prueba

1. Corré el job de ingesta y verificá que bronce tenga datos.
2. Insertá el evento de control `chk-utc-001` con `event_ts = 2026-11-27T15:00:00Z` (lo usa el check de UTC).
3. Ejecutá la solución de referencia para calcular `FIRMA_GOLD_REFERENCIA` (ver `check_entrega.py`).
4. Ejecutá `check_entrega.py` después de la entrega del candidato.

## Pendiente antes de usar

- Escribir la solución de referencia (`src/transformaciones.py` completo) y guardarla en este repo o en uno aparte.
- Confirmar que este repo sea privado antes de cargar las respuestas.
