from pathlib import Path
import pandas as pd
import numpy as np
import time
from datetime import datetime

BASE = Path(__file__).resolve().parent
ventas_path = BASE / "data_sources" / "ventas_ecommerce.csv"
crm_path = BASE / "data_sources" / "crm_clientes.csv"

def load_initial_state():
    df_ventas = pd.read_csv(ventas_path, parse_dates=["fecha"])
    df_crm = pd.read_csv(crm_path, parse_dates=["fecha_alta"])

    last_id_venta = df_ventas["id_venta"].max()
    clientes_ids = df_crm["id_cliente"].tolist()

    return last_id_venta, clientes_ids

def append_new_sale(last_id_venta, clientes_ids):
    last_id_venta += 1
    now = datetime.now()

    new_row = pd.DataFrame({
        "id_venta": [last_id_venta],
        "id_cliente": [np.random.choice(clientes_ids)],
        "fecha": [now],
        "canal": [np.random.choice(["Web", "App"])],
        "monto": [float(np.round(np.random.gamma(3, 40), 2))]
    })

    # Append SIN cabecera
    new_row.to_csv(ventas_path, mode="a", header=False, index=False)
    print(f"[{now.strftime('%H:%M:%S')}] Nueva venta generada con id_venta={last_id_venta}")

    return last_id_venta

if __name__ == "__main__":
    last_id_venta, clientes_ids = load_initial_state()
    print("🔄 Iniciando simulación de nuevos datos (Ctrl + C para detener)...")

    try:
        while True:
            last_id_venta = append_new_sale(last_id_venta, clientes_ids)
            time.sleep(10)  # cada 10 segundos
    except KeyboardInterrupt:
        print("\n⏹ Simulación detenida por el usuario.")
