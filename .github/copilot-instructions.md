# Datalake Project - AI Coding Agent Instructions

## Project Overview

This is a **data lake setup and management project** for a Latin American e-commerce/multi-channel business. It establishes a three-tier medallion architecture pattern (Raw → Processed → Curated) for ingesting and transforming data from three primary sources: CRM, Sales, and Advertising platforms.

**Key Purpose:** Initialize folder structures and generate minimal seed data for development/testing workflows.

## Architecture & Data Flow

### Directory Structure (Three-Tier Medallion Pattern)

```
datalake/
├── raw/              # Unmodified source data as-is
│   ├── crm/         # Customer relationship management data
│   ├── ventas/      # E-commerce transaction data
│   └── ads/         # Advertising campaign performance data
├── processed/       # Cleaned, deduplicated, standardized data
│   ├── crm/
│   ├── ventas/
│   └── ads/
└── curated/         # Business-ready analytical datasets
    └── modelos_negocio/  # Business models & KPI tables
data_sources/        # Initial CSV ingestion point
```

### Data Sources & Schemas

1. **CRM (`crm_clientes.csv`)**
   - `id_cliente` (int): Primary key
   - `fecha_alta` (datetime): Customer registration date
   - `genero` (str): 'M' or 'F'
   - `segmento` (str): Customer lifecycle stage ("Nuevo", "Recurrente", "VIP")
   - `ciudad` (str): Location (Lima, Arequipa, Trujillo, etc.)

2. **Ventas (`ventas_ecommerce.csv`)**
   - `id_venta` (int): Transaction ID
   - `id_cliente` (int): Foreign key to CRM
   - `fecha` (datetime): Transaction date
   - `canal` (str): Sales channel ("Web", "App")
   - `monto` (float): Transaction amount

3. **Ads (`ads_campanias.csv`)**
   - `id_campania` (int): Campaign ID
   - `plataforma` (str): Platform ("Meta", "Google Ads")
   - `fecha` (datetime): Campaign date
   - `costo` (float): Campaign spend
   - `clics` (int): Click volume
   - `conversiones` (int): Conversion count
   - `id_cliente` (int): Associated customer

### Key Relationships

- **CRM → Ventas:** One-to-many via `id_cliente`
- **CRM → Ads:** One-to-many via `id_cliente` (simplified; real systems may use impression-level mapping)
- **Time Series:** All datasets use `fecha` (date) for temporal analysis

## Development Workflow

### Setup & Initialization

```bash
# Run setup to create folder structure and seed data
python setup_datalake.py
# Output: ✅ Estructura creada y datos mínimos generados.
```

**What it does:**
- Creates 9 subdirectories under `datalake/` (3 tiers × 3 sources)
- Creates `data_sources/` directory
- Generates 3 minimal CSV files with realistic sample data

### Key Patterns & Conventions

1. **Path Handling:** Always use `pathlib.Path` from `BASE` constant. Example:
   ```python
   BASE = Path(__file__).resolve().parent
   (BASE / "datalake" / "raw" / "crm").mkdir(parents=True, exist_ok=True)
   ```

2. **Data Generation:** Use pandas DataFrames, convert to CSV. Include realistic Peruvian cities (Lima, Arequipa, Trujillo) and Spanish column names.

3. **Idempotency:** All directory creation uses `mkdir(exist_ok=True)` to allow re-runs without errors.

4. **Minimal Data:** Seed data is intentionally small (5 customers, 5 sales, 3 campaigns) for fast iteration and CI/CD compatibility.

## Extension Points

When adding new features:

1. **New Data Source:** Add folder under `raw/`, `processed/`, and `curated/`; extend `create_folders()` and create corresponding CSV in `data_sources/`.

2. **Data Transformation:** Create separate ETL scripts (e.g., `etl_crm.py`, `etl_ventas.py`) that read from `raw/` and write to `processed/`.

3. **Analytical Models:** Place business logic in `curated/modelos_negocio/` and document join logic between CRM, Ventas, and Ads.

## Dependencies

- `pandas`: DataFrame manipulation and CSV I/O
- `numpy`: Included in minimal_data (currently unused; keep for future numerical operations)
- Standard library: `pathlib` for path operations

## Notes for AI Agents

- **Spanish Naming:** Column and folder names follow Spanish convention (`id_cliente`, `fecha`, `monto`, `segmento`). Maintain consistency.
- **Timezone Naive:** Dates are timezone-naive; confirm if timezone handling is needed for production.
- **Referential Integrity:** Seed data maintains foreign key consistency (all `id_cliente` in ventas/ads exist in CRM).
- **Scalability:** Current structure supports growth to millions of rows by adding partitioning (e.g., by year/month in raw/ directories).
