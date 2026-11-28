# Errores plantados (solo evaluador)

El candidato debe encontrar al menos tres, y explicar por qué son un problema. La cantidad y la calidad de la explicación pesan en el bloque de criterio.

| # | Ubicación | Error | Impacto | Cómo detectarlo |
|---|---|---|---|---|
| 1 | `src/transformaciones.py` · `deduplicar_por_event_id` | Deduplica por `merchant_id`, no por `event_id` | Se pierden eventos legítimos de un mismo comercio | Conteo de silver vs. bronce; test `test_una_fila_por_event_id` |
| 2 | `src/transformaciones.py` · `normalizar_monto` | Convierte `amount` a `double` | Error de redondeo en montos; contrato pide `decimal(18,2)` | Revisar tipo en el schema; test `test_amount_es_decimal` |
| 3 | `src/transformaciones.py` · `convertir_ts_utc` | Aplica `from_utc_timestamp` a `America/Costa_Rica` | Los timestamps quedan corridos 6 horas, en hora local | Evento `chk-utc-001`; test `test_event_ts_es_utc` |
| 4 | `src/transformaciones.py` · `ESQUEMA_PAYLOAD` | `amount` como string sin validar; `event_id` nullable | Registros inválidos pasan a silver si no se validan | Revisar validación en `validar_registros` |
| 5 | `tests/test_gold.py` · `test_totales_cuadran` | `assert True` como placeholder | El test siempre pasa aunque los totales estén mal | Leer el test; el candidato debe reemplazarlo |
| 6 | `legacy/pipeline_legado.py` | `coalesce(1)`, `overwrite` completo, `cast("double")`, sin broadcast del catálogo de comercios | Costo, lentitud y pérdida de precisión | Parte de optimización; ver `respuestas_esperadas.md` |
| 7 | `src/transformaciones.py` · `convertir_a_usd` | Join por fecha exacta con `tipos`, sin usar la última tasa anterior | Los eventos de fin de semana y feriados quedan con `monto_usd` nulo sin aviso | Test `test_fin_de_semana_usa_tipo_del_viernes` y `test_monto_usd_no_nulo_para_crc`; check 8c del evaluador |

## Señales de alarma

- Credenciales hardcodeadas en notebooks.
- Carga completa en silver o gold sin justificar.
- Tests modificados para que pasen, en vez de corregir el código.
- Código generado por IA que el candidato no puede explicar línea por línea.
