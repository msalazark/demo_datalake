from pathlib import Path
import pandas as pd
import numpy as np
from datetime import datetime
import time

BASE = Path(__file__).resolve().parent

raw = BASE / "datalake" / "raw"
processed = BASE / "datalake" / "processed"
curated = BASE / "datalake" / "curated" / "modelos_negocio"


def run_etl_once():
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    # 1. Leer fuentes (sin parse_dates para ads)
    crm_path = BASE / "data_sources" / "crm_clientes.csv"
    ventas_path = BASE / "data_sources" / "ventas_ecommerce.csv"
    ads_path = BASE / "data_sources" / "ads_campanias.csv"

    df_crm = pd.read_csv(crm_path)
    df_ventas = pd.read_csv(ventas_path)
    df_ads = pd.read_csv(ads_path)

    # --- conversión de fechas SOLO donde existan ---
    if "fecha_alta" in df_crm.columns:
        df_crm["fecha_alta"] = pd.to_datetime(df_crm["fecha_alta"], errors="coerce")

    if "fecha" in df_ventas.columns:
        df_ventas["fecha"] = pd.to_datetime(df_ventas["fecha"], errors="coerce")

    # df_ads no tiene 'fecha', así que no hacemos nada aquí

    # 2. Guardar snapshot RAW (tal cual vienen los datos ORIGINALES)
    raw_crm_path = raw / "crm"
    raw_ventas_path = raw / "ventas"
    raw_ads_path = raw / "ads"

    raw_crm_path.mkdir(parents=True, exist_ok=True)
    raw_ventas_path.mkdir(parents=True, exist_ok=True)
    raw_ads_path.mkdir(parents=True, exist_ok=True)

    df_crm.to_csv(raw_crm_path / f"crm_clientes_{timestamp}.csv", index=False)
    df_ventas.to_csv(raw_ventas_path / f"ventas_ecommerce_{timestamp}.csv", index=False)
    df_ads.to_csv(raw_ads_path / f"ads_campanias_{timestamp}.csv", index=False)

    # 3. Enriquecer ADS con un id_cliente sintético (para poder unir con LTV)
    if "id_cliente" not in df_ads.columns:
        # Asignamos clientes aleatorios de los que existen en CRM
        clientes_ids = df_crm["id_cliente"].tolist()
        df_ads["id_cliente"] = np.random.choice(clientes_ids, size=len(df_ads))
        # (si quieres que esto sea determinista, luego vemos cómo fijar la semilla)

    # 4. PROCESSED (datos limpios / estandarizados)
    processed_crm_path = processed / "crm"
    processed_ventas_path = processed / "ventas"
    processed_ads_path = processed / "ads"

    processed_crm_path.mkdir(parents=True, exist_ok=True)
    processed_ventas_path.mkdir(parents=True, exist_ok=True)
    processed_ads_path.mkdir(parents=True, exist_ok=True)

    if "segmento" in df_crm.columns:
        df_crm["segmento"] = df_crm["segmento"].astype(str).str.upper()

    df_crm.to_parquet(processed_crm_path / "crm_clientes.parquet", index=False)
    df_ventas.to_parquet(processed_ventas_path / "ventas_ecommerce.parquet", index=False)
    df_ads.to_parquet(processed_ads_path / "ads_campanias.parquet", index=False)

    # 5. CURATED: modelo sencillo LTV por campaña

    # LTV por cliente (ventas)
    if {"id_cliente", "monto"}.issubset(df_ventas.columns):
        ltv_cliente = (
            df_ventas
            .groupby("id_cliente", as_index=False)["monto"]
            .sum()
            .rename(columns={"monto": "LTV"})
        )
    else:
        print(f"[{datetime.now().strftime('%H:%M:%S')}] ⚠️ No se puede calcular LTV: faltan columnas en ventas.")
        return

    # Join campañas–clientes usando el id_cliente sintético
    df_ads_join = df_ads.merge(ltv_cliente, on="id_cliente", how="left")

    df_ltv_campania = (
        df_ads_join
        .groupby(["id_campania", "plataforma"], as_index=False)
        .agg(
            clientes_afectados=("id_cliente", "nunique"),
            LTV_promedio=("LTV", "mean"),
            costo=("costo", "first")  # simplificación
        )
    )

    df_ltv_campania["LTV_promedio"] = df_ltv_campania["LTV_promedio"].fillna(0.0)
    df_ltv_campania["ROAS_simple"] = (
        df_ltv_campania["LTV_promedio"] * df_ltv_campania["clientes_afectados"]
        / df_ltv_campania["costo"].replace(0, np.nan)
    )

    curated.mkdir(parents=True, exist_ok=True)
    df_ltv_campania.to_parquet(curated / "ltv_por_campania.parquet", index=False)

    print(f"[{datetime.now().strftime('%H:%M:%S')}] ✅ ETL ejecutado. Ventas totales: {len(df_ventas)}")


if __name__ == "__main__":
    print("🚀 Iniciando loop ETL (ejecución cada 60 segundos). Ctrl + C para detener.")
    try:
        while True:
            try:
                run_etl_once()
            except Exception as e:
                print(f"[{datetime.now().strftime('%H:%M:%S')}] ❌ Error en ETL: {e}")
            time.sleep(60)
    except KeyboardInterrupt:
        print("\n⏹ Loop ETL detenido por el usuario.")
