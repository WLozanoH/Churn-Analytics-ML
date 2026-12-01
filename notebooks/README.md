# Notebooks

Ejecutar en orden desde la raíz del repositorio:

1. `01_eda_telecomx.ipynb`
2. `02_prediccion_churn.ipynb`

Ambos leen `data/raw/data.json` por defecto; la ruta puede ajustarse con `TELECOMX_DATA_PATH` en `.env`. Guardan cada figura exportada dentro de `docs/figures/`. Los notebooks se mantienen sin salidas serializadas para no publicar filas de clientes; ejecútalos localmente con el JSON autorizado.
