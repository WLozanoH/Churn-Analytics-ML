# Churn Analytics ML — Telecom X

Proyecto modular de análisis de evasión de clientes (churn) y modelado predictivo. El análisis principal vive en dos notebooks; `src/churn_analytics/` concentra las operaciones reutilizables de carga, limpieza y modelado.

## Inicio rápido (Windows)

Requiere Python 3.14 y Git.

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install -e .
Copy-Item .env.example .env
```

Coloca `TelecomX_Data.json` en `data/raw/` (esa carpeta y sus datos están excluidos de Git). Si el archivo está en otra ubicación, edita `TELECOMX_DATA_PATH` en `.env`. Luego abre Jupyter:

```powershell
jupyter lab
```

Ejecuta los notebooks en orden:

1. `notebooks/01_eda_telecomx.ipynb` — inspección, limpieza, diccionario práctico y EDA.
2. `notebooks/02_prediccion_churn.ipynb` — preparación, validación cruzada, selección del modelo y evaluación final.

Los gráficos que generan los notebooks se guardan en `docs/figures/`. No se versiona el dataset ni se incluyen resultados sintéticos como si provinieran de los datos reales.

## Estructura

```text
.
├── .github/workflows/quality.yml
├── data/raw/                   # JSON local, ignorado por Git
├── docs/
│   ├── diccionario_de_datos.md
│   └── figures/                # PNG generados por los notebooks
├── documentacion/              # metodología, instalación y decisiones
├── notebooks/                  # EDA y predicción (flujo principal)
├── src/churn_analytics/        # funciones reutilizables
├── tests/                      # pytest con datos pequeños sintéticos
├── .env.example
├── pyproject.toml
└── requirements.txt
```

## Calidad y pruebas

```powershell
python -m ruff check .
python -m ruff format --check .
python -m pytest
```

El workflow **Hammam - Code Quality and Tests** corre en cada push a `main`, `feature/**`, `fix/**` y `chore/**`, y en cada Pull Request dirigido a `main`. Los checks deben pasar antes del merge; el workflow no ejecuta notebooks porque requieren el dataset local, pero sí verifica el paquete y sus pruebas unitarias.

## Empaquetado editable

`pyproject.toml` configura el paquete con layout `src/`, dependencias y pytest/Ruff. `python -m pip install -e .` instala el paquete en modo editable: los cambios de código se reflejan sin reinstalar.

## Datos y reproducibilidad

El archivo fuente contiene información de clientes. Mantén el JSON y el `.env` fuera de Git. Consulta [`docs/diccionario_de_datos.md`](docs/diccionario_de_datos.md) y [`documentacion/flujo_del_proyecto.md`](documentacion/flujo_del_proyecto.md) antes de interpretar métricas. Las métricas del modelo se calculan con separación estratificada y validación cruzada; no hay puntuaciones publicadas hasta ejecutar el flujo con el archivo real.
