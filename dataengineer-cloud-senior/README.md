# Prueba: Data Engineer Cloud Senior (solo evaluador)

Contiene respuestas, errores plantados y la rúbrica. No se comparte con candidatos.

## Contenido

- `validacion/check_entrega.py`: validaciones automáticas. Ejecutar en una notebook de Databricks después de que el candidato corra 02 y 03.
- `errores_plantados.md`: errores intencionales en el starter. Deben detectarse y explicarse.
- `respuestas_esperadas.md`: respuestas de referencia para la sección de preguntas.
- `rubrica.md`: criterios, pesos y descriptores 1 a 4.

## Antes de cada prueba

1. Corré el job de ingesta y verificá que bronce tenga datos.
2. Insertá el evento de control `chk-utc-001` con `event_ts = 2026-11-27T15:00:00Z` (lo usa el check de UTC).
3. Verificá que `raw_data.tipo_cambio` tenga datos. Si el ambiente no tiene salida a internet, cargala con tasas sintéticas (ver nota abajo).
4. Ejecutá la solución de referencia para calcular `FIRMA_GOLD_REFERENCIA` (ver `check_entrega.py`).
5. Ejecutá `check_entrega.py` después de la entrega del candidato.

### Nota sobre tipo de cambio

Frankfurter publica tasas reales que cambian cada día. Por eso:

- La firma de gold solo es válida si la tabla `raw_data.tipo_cambio` está congelada. Usá una copia fija, con tasas sintéticas, tanto para la referencia como para la entrega.
- El check de tipo de cambio valida columnas y rango, no valores exactos, para que funcione con la API real.

## Pendiente antes de usar

- Escribir la solución de referencia (`src/transformaciones.py` completo).
- Confirmar que el repo sea privado antes de cargar las respuestas.
