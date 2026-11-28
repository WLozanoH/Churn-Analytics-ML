# Flujo del proyecto

## Alcance

El repositorio convierte los desarrollos de EDA y predicción de Telecom X en dos notebooks reproducibles y un paquete Python pequeño. La exploración conserva el DataFrame para describir el problema; las decisiones reutilizables —carga/normalización, limpieza y pipelines de ML— quedan en `src/churn_analytics/`.

## Preparación de los datos

1. Obtener el JSON fuente por el canal autorizado y guardarlo localmente en `data/raw/TelecomX_Data.json`, o establecer `TELECOMX_DATA_PATH` en `.env`.
2. No subir el JSON, credenciales, archivos `.env` ni datos derivados que puedan identificar clientes.
3. `load_data` aplana los objetos anidados usando nombres separados por puntos. `clean_data` estandariza nombres/texto, convierte `Churn` a 0/1 y `account.charges.total` a numérico; los importes vacíos quedan como valores faltantes para imputarlos dentro del pipeline.
4. Las figuras se escriben en `docs/figures/` desde las celdas de los notebooks.

## Notebook 1 — EDA

Inspecciona dimensiones, esquema, faltantes, duplicados y distribución de la variable objetivo. Presenta la evasión por contrato y su relación con antigüedad y facturación. Las tasas por segmento se comparan dentro del segmento (no solo mediante conteos absolutos), y cada figura se exporta en PNG.

## Notebook 2 — predicción

Excluye el identificador y `customer.gender` del modelo; conserva esta última solo para análisis descriptivo y futuras comprobaciones de equidad. Divide los datos con `stratify=y`, dejando un test holdout intacto. Compara baseline mayoritario, regresión logística ponderada y Random Forest ponderado mediante `StratifiedKFold` sobre entrenamiento. La selección prioriza recall de churn y se documenta; el test se usa una sola vez para la evaluación final. Imputación, escalado y one-hot encoding se aprenden en el pipeline en cada fold para evitar fuga de información.

Las métricas deben interpretarse junto con precision, recall, F1 y matriz de confusión. Antes de usar predicciones operativamente, definir el costo de falsos positivos/falsos negativos, calibrar umbrales con validación y revisar estabilidad y equidad por segmentos.

## Decisiones técnicas

- `src/` y `pyproject.toml` permiten instalar el paquete con `pip install -e .`.
- `.env` configura la ruta local del JSON; `.env.example` es la plantilla versionable.
- El JSON fuente no se versiona. Las pruebas usan fixtures mínimos sintéticos y no publican métricas de negocio.
- GitHub Actions ejecuta Ruff (`check`, `format --check`) y pytest en push/PR. Los notebooks no se ejecutan en CI porque dependen del dataset local.
