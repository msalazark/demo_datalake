import streamlit as st
import pandas as pd
from pathlib import Path
import time

BASE = Path(__file__).resolve().parent
CURATED = BASE / "datalake" / "curated" / "modelos_negocio"

st.set_page_config(page_title="Demo Datalake MVP", layout="wide")

st.title("🔍 Demo Datalake Local - Flujo en Vivo")

# Auto-refresh cada 30 segundos
st.caption("Esta vista se actualiza automáticamente cada 30 segundos.")
st_autorefresh = st.rerun  # fallback si quieres algo manual

# Pequeño hack con botón para no recargar demasiado en pruebas
if st.button("🔄 Actualizar ahora"):
    st.rerun()

# Cargar datos
ltv_file = CURATED / "ltv_por_campania.parquet"

if not ltv_file.exists():
    st.warning("Aún no se ha generado el modelo LTV. Espera a que corra el ETL (1 minuto) o verifica el script.")
    st.stop()

df = pd.read_parquet(ltv_file)

st.subheader("Resumen general")

col1, col2, col3 = st.columns(3)
col1.metric("Campañas activas", len(df))
col2.metric("Clientes únicos", int(df["clientes_afectados"].sum()))
col3.metric("ROAS promedio", f"{df['ROAS_simple'].mean():.2f}")

st.subheader("LTV por campaña")

st.dataframe(
    df[["id_campania", "plataforma", "clientes_afectados", "LTV_promedio", "costo", "ROAS_simple"]]
       .sort_values("ROAS_simple", ascending=False)
)

st.subheader("ROAS por plataforma")
platform_summary = (
    df.groupby("plataforma", as_index=False)
      .agg(
          campañas=("id_campania", "count"),
          ROAS_promedio=("ROAS_simple", "mean")
      )
)

st.bar_chart(
    platform_summary.set_index("plataforma")["ROAS_promedio"]
)

st.caption(f"Última actualización de archivo: {time.ctime(ltv_file.stat().st_mtime)}")
