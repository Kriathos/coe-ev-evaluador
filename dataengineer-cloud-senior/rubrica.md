# Rúbrica (solo evaluador)

Cada criterio se califica de 1 a 4. Puntaje final = suma de (calificación / 4) × peso.

| Bloque | Peso | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| Ingesta Databricks (Autoloader o streaming, checkpoints) | 20% | No corre o no usa checkpoint | Corre, sin checkpoint o sin justificar | Corre, checkpoint correcto, elección justificada | Además maneja errores, esquema y reprocesos |
| Calidad y modelado medallion | 25% | Silver con errores de tipo o duplicados | Silver limpio, sin cuarentena | Silver y cuarentena con motivo; gold correcto | Gold idempotente, reglas explícitas, decimal exacto |
| Idempotencia y validación | 15% | No hay pruebas | Pruebas que pasan sin validar nada | Pruebas reales de conteo y duplicados | Doble corrida verificada, firma de contenido |
| Diseño ADF y API (escrito) | 15% | Ausente o genérico | Describe herramientas sin trade-offs | Metadata-driven, auth y consumo razonados | Además costos, observabilidad y evolución |
| Criterio en la defensa | 25% | No puede explicar su código | Explica lo que escribió | Explica decisiones y trade-offs | Detecta errores de IA, reconoce límites y propone mejoras |

## Checklist de corte

- Menos de 2 errores plantados detectados: máximo 2 en el bloque de criterio.
- Credenciales expuestas en el código: descalificación.
- Tests modificados para pasar sin corregir el código: penalización fuerte.
