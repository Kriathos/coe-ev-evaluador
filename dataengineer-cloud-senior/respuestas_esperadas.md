# Respuestas esperadas (solo evaluador)

Usalas como referencia, no como lista de verificación literal. Buscá razonamiento, no palabras exactas.

## Preguntas de la sección de defensa

1. **¿Qué pasa si el mismo archivo llega dos veces?**
   Autoloader lleva registro de archivos procesados en su checkpoint, así que no lo vuelve a leer. En Structured Streaming el checkpoint guarda los offsets. Para la idempotencia de silver y gold, el `MERGE` por clave evita duplicados aunque el dato se reprocese.

2. **¿Qué se hace con un registro que falla una regla?**
   Va a cuarentena con `motivo_rechazo`. Se descarta solo si el negocio lo acepta, y se deja registro del conteo. No se descarta en silencio.

3. **¿Autoloader o Structured Streaming para este caso?**
   Autoloader cuando la fuente son archivos (por ejemplo, Event Hub Capture en ADLS). Structured Streaming con `availableNow` cuando la fuente es el endpoint de Event Hubs. Si los eventos llegaran cada segundo, conviene streaming continuo o Spark Declarative Pipelines, y revisar el costo del cluster.

4. **¿Cómo manejar un cambio de esquema en la fuente?**
   Autoloader con `schemaEvolutionMode` y un schema location. En silver, validar contra el contrato, mandar lo nuevo a cuarentena y alertar, no romper la tabla.

5. **¿Cómo parametrizar ADF para una fuente nueva?**
   Metadata en una tabla de control (fuente, destino, ruta, tipo de carga, watermark) y pipelines genéricos que la leen. Sin tocar código por fuente.

6. **¿Qué se expone por API y cómo se protege?**
   Gold, con autenticación por Entra ID, límites de tasa en APIM, y caché si el consumo es repetitivo. Un SQL Warehouse o Databricks Apps son opciones válidas si justifican la elección.

7. **¿Qué revisaron del código generado por IA?**
   Esperamos que mencionen los errores de `errores_plantados.md`, con cómo los detectaron.

8. **¿Qué cambiarían primero en el pipeline legado?**
   Carga incremental en vez de full reload; quitar `coalesce(1)`; usar `decimal` en vez de `double`; broadcast del catálogo de comercios; revisar cluster y costos en DBUs.

9. **¿Qué métricas de observabilidad pondrían?**
   Frescura de gold (tiempo desde la última corrida exitosa), conteo de cuarentena por día, tasa de rechazo, duración del job, y alertas por fallo o por cuarentena anormal.

10. **¿Cómo manejan el tipo de cambio?**
    Consultan la API de Frankfurter y guardan las tasas en `raw_data.tipo_cambio` con la fecha, para no depender de la API en cada corrida. Para un fin de semana usan la última tasa anterior, y lo dejan documentado. Si la API no responde, usan la última tasa guardada y alertan, sin inventar tasas. Reconocen que Frankfurter da tasas de referencia y no compra o venta, y que la elección tiene impacto en el negocio. Esperamos que mencionen que la API pública tasas que cambian cada día, por eso el check compara forma y rango, no el valor exacto.

## Señales de una buena respuesta

- Explica trade-offs, no solo elige una opción.
- Reconoce qué no alcanzó a hacer y por qué.
- Relaciona la respuesta con el código que escribió.
