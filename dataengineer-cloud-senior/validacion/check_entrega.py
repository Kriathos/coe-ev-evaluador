# Databricks notebook source
# Validación automática de la entrega. Solo para el evaluador.
# Requiere que el candidato haya ejecutado 02_silver y 03_gold.

import time

from pyspark.sql import functions as F

CATALOGO = "prueba_ingesta"
TABLA_SILVER = f"{CATALOGO}.silver.pagos_eventos"
TABLA_CUARENTENA = f"{CATALOGO}.silver.pagos_cuarentena"
TABLA_GOLD = f"{CATALOGO}.gold.resumen_diario_comercio"
TABLA_TIPO_CAMBIO = f"{CATALOGO}.raw_data.tipo_cambio"
COLUMNAS_GOLD = {"fecha", "merchant_id", "currency", "monto_aprobado", "monto_aprobado_usd",
                 "cantidad_aprobados", "cantidad_rechazados"}
CLAVE_GOLD = ["fecha", "merchant_id", "currency"]

# Completar con la firma de la solución de referencia (ver función firma).
# Si es None, el check de idempotencia se omite.
FIRMA_GOLD_REFERENCIA = None

resultados = []


def check(nombre, ok, detalle=""):
    resultados.append((nombre, bool(ok), detalle))


def firma(df, columnas):
    """Hash estable del contenido de una tabla, ordenado por columnas."""
    filas = df.select(*columnas).collect()
    texto = "\n".join(sorted("|".join(str(v) for v in f) for f in filas))
    import hashlib
    return hashlib.sha256(texto.encode()).hexdigest()


inicio = time.time()

silver = spark.table(TABLA_SILVER)
cuarentena = spark.table(TABLA_CUARENTENA)
gold = spark.table(TABLA_GOLD)

# 1. Silver: una fila por event_id
dups = silver.groupBy("event_id").count().filter("count > 1").count()
check("silver: sin duplicados por event_id", dups == 0, f"duplicados={dups}")

# 2. Silver: amount decimal
tipo_amount = dict(silver.dtypes)["amount"]
check("silver: amount es decimal", tipo_amount.startswith("decimal"), tipo_amount)

# 3. Silver: sin eventos inválidos de ejemplo (monto negativo, moneda EUR)
malos = silver.filter((F.col("amount") <= 0) | (~F.col("currency").isin("CRC", "USD"))).count()
check("silver: sin montos <= 0 ni monedas inválidas", malos == 0, f"filas={malos}")

# 4. Silver: timestamp UTC con evento de control
# Nota: comparar con el cluster en UTC. Si la sesión usa otra zona, ajustar.
ctrl = silver.filter("event_id = 'chk-utc-001'").select("event_ts").collect()
ok_utc = bool(ctrl) and ctrl[0][0].hour == 15
check("silver: timestamps en UTC (evento chk-utc-001)", ok_utc, str(ctrl))

# 5. Cuarentena: con motivo
tiene_motivo = "motivo_rechazo" in cuarentena.columns
check("cuarentena: existe columna motivo_rechazo", tiene_motivo, str(cuarentena.columns))
check("cuarentena: no vacía", cuarentena.count() > 0, f"filas={cuarentena.count()}")

# 6. Gold: columnas del contrato
faltan = COLUMNAS_GOLD - set(gold.columns)
check("gold: columnas del contrato", not faltan, f"faltan={sorted(faltan)}")

# 7. Gold: clave primaria única
dups_gold = gold.groupBy(*CLAVE_GOLD).count().filter("count > 1").count()
check("gold: clave primaria única", dups_gold == 0, f"duplicados={dups_gold}")

# 8. Gold: idempotencia (comparar con la firma de referencia)
if FIRMA_GOLD_REFERENCIA is None:
    check("gold: idempotencia (firma)", True, "omitido: FIRMA_GOLD_REFERENCIA no definida")
else:
    actual = firma(gold, sorted(COLUMNAS_GOLD))
    check("gold: contenido coincide con referencia", actual == FIRMA_GOLD_REFERENCIA, actual)

# 8b. Tipo de cambio: tabla cargada desde la API, con forma esperada.
# No se compara el valor exacto: la API publica tasas diarias y cambian.
tipos = spark.table(TABLA_TIPO_CAMBIO)
tipos_tipos = dict(tipos.dtypes)
check("tipo_cambio: columnas fecha (date) y tipo_cambio (numérico)",
      tipos_tipos.get("fecha") == "date"
      and (tipos_tipos.get("tipo_cambio") in ("double", "float")
           or str(tipos_tipos.get("tipo_cambio", "")).startswith("decimal")),
      str(tipos.dtypes))
rango = tipos.agg(F.min("tipo_cambio").alias("mn"), F.max("tipo_cambio").alias("mx")).first()
check("tipo_cambio: tasas en rango CRC -> USD plausible (0 < tasa < 0.01)",
      rango["mn"] is not None and 0 < rango["mn"] and rango["mx"] < 0.01,
      f"min={rango['mn']} max={rango['mx']}")

# 8c. Gold: monto en USD presente cuando hay aprobados
sin_usd = gold.filter((F.col("monto_aprobado") > 0) & F.col("monto_aprobado_usd").isNull()).count()
check("gold: monto_aprobado_usd no nulo cuando hay aprobados", sin_usd == 0, f"filas={sin_usd}")

# 9. Tiempo de la consulta de gold (referencia informativa)
t0 = time.time()
gold.count()
check("gold: consulta rápida (< 5 s)", (time.time() - t0) < 5, f"{time.time() - t0:.2f}s")

print(f"Duración de la validación: {time.time() - inicio:.1f}s\n")
for nombre, ok, detalle in resultados:
    print(("OK   " if ok else "FALLA"), nombre, "|", detalle)

total_ok = sum(1 for _, ok, _ in resultados if ok)
print(f"\nResumen: {total_ok}/{len(resultados)} checks OK")
