from pathlib import Path
import pandas as pd
import numpy as np

BASE = Path(__file__).resolve().parent

def create_folders():
    (BASE / "data_sources").mkdir(exist_ok=True)
    # RAW
    (BASE / "datalake" / "raw" / "crm").mkdir(parents=True, exist_ok=True)
    (BASE / "datalake" / "raw" / "ventas").mkdir(parents=True, exist_ok=True)
    (BASE / "datalake" / "raw" / "ads").mkdir(parents=True, exist_ok=True)
    # PROCESSED
    (BASE / "datalake" / "processed" / "crm").mkdir(parents=True, exist_ok=True)
    (BASE / "datalake" / "processed" / "ventas").mkdir(parents=True, exist_ok=True)
    (BASE / "datalake" / "processed" / "ads").mkdir(parents=True, exist_ok=True)
    # CURATED
    (BASE / "datalake" / "curated" / "modelos_negocio").mkdir(parents=True, exist_ok=True)

def create_minimal_data():
    # ---------- CRM mínimo ----------
    clientes = pd.DataFrame({
        "id_cliente": [1, 2, 3, 4, 5],
        "fecha_alta": pd.to_datetime([
            "2024-01-01", "2024-02-10", "2024-03-05", "2024-04-15", "2024-05-20"
        ]),
        "genero": ["M", "F", "F", "M", "M"],
        "segmento": ["Nuevo", "Nuevo", "Recurrente", "Recurrente", "VIP"],
        "ciudad": ["Lima", "Lima", "Arequipa", "Trujillo", "Lima"]
    })
    clientes.to_csv(BASE / "data_sources" / "crm_clientes.csv", index=False)

    # ---------- Ventas mínimas ----------
    ventas = pd.DataFrame({
        "id_venta": [1, 2, 3, 4, 5],
        "id_cliente": [1, 2, 3, 3, 5],
        "fecha": pd.to_datetime([
            "2024-06-01", "2024-06-05", "2024-06-10", "2024-06-15", "2024-06-20"
        ]),
        "canal": ["Web", "Web", "App", "Web", "App"],
        "monto": [120.0, 200.0, 50.0, 300.0, 80.0]
    })
    ventas.to_csv(BASE / "data_sources" / "ventas_ecommerce.csv", index=False)

    # ---------- Ads mínimas ----------
    ads = pd.DataFrame({
        "id_campania": [1, 2, 3],
        "plataforma": ["Meta", "Google Ads", "Meta"],
        "fecha": pd.to_datetime(["2024-06-01", "2024-06-01", "2024-06-02"]),
        "costo": [500.0, 800.0, 300.0],
        "clics": [1000, 1500, 600],
        "conversiones": [50, 80, 30],
        # asignamos clientes a modo de ejemplo
        "id_cliente": [1, 2, 3]
    })
    ads.to_csv(BASE / "data_sources" / "ads_campanias.csv", index=False)

if __name__ == "__main__":
    create_folders()
    create_minimal_data()
    print("✅ Estructura creada y datos mínimos generados.")
