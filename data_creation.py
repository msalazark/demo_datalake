import pandas as pd
import numpy as np

# ---------- CRM ----------
n_clientes = 500
clientes = pd.DataFrame({
    "id_cliente": range(1, n_clientes+1),
    "fecha_alta": pd.to_datetime("2023-01-01") + pd.to_timedelta(np.random.randint(0, 365, n_clientes), unit="D"),
    "genero": np.random.choice(["M", "F"], n_clientes),
    "segmento": np.random.choice(["Nuevo", "Recurrente", "VIP"], n_clientes, p=[0.5, 0.4, 0.1]),
    "ciudad": np.random.choice(["Lima", "Arequipa", "Trujillo"], n_clientes)
})
clientes.to_csv("data_sources/crm_clientes.csv", index=False)

# ---------- Ventas ----------
n_ventas = 3000
ventas = pd.DataFrame({
    "id_venta": range(1, n_ventas+1),
    "id_cliente": np.random.choice(clientes["id_cliente"], n_ventas),
    "fecha": pd.to_datetime("2023-01-01") + pd.to_timedelta(np.random.randint(0, 365, n_ventas), unit="D"),
    "canal": np.random.choice(["Web", "App"], n_ventas),
    "monto": np.round(np.random.gamma(3, 50, n_ventas), 2)
})
ventas.to_csv("data_sources/ventas_ecommerce.csv", index=False)

# ---------- Ads ----------
n_campanias = 50
campanias = pd.DataFrame({
    "id_campania": range(1, n_campanias+1),
    "plataforma": np.random.choice(["Meta", "Google Ads"], n_campanias),
    "costo": np.round(np.random.uniform(100, 5000, n_campanias), 2),
    "clics": np.random.randint(100, 10000, n_campanias),
    "conversiones": np.random.randint(10, 1000, n_campanias)
})
campanias.to_csv("data_sources/ads_campanias.csv", index=False)
