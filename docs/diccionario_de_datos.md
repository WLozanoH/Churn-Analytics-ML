# Diccionario de datos — Telecom X

El JSON de origen contiene registros anidados; `load_data` los aplana en columnas con puntos, por ejemplo `customer.tenure`. El esquema descrito abajo corresponde al contrato mostrado en los notebooks fuente y debe verificarse contra el JSON local antes de interpretar cada ejecución.

| Campo aplanado | Descripción | Tipo / tratamiento |
|---|---|---|
| `customerid` | Identificador único del cliente. | Texto; solo trazabilidad, se excluye del modelo. |
| `churn` | Indica si el cliente canceló el servicio. | Objetivo; `yes/no` se transforma a `1/0`. |
| `customer.gender` | Género reportado. | Categórico; solo EDA, no se usa como predictor. |
| `customer.seniorcitizen` | Indicador de cliente adulto mayor según la definición de origen. | Binario. |
| `customer.partner` | Indica si tiene pareja. | Categórico sí/no. |
| `customer.dependents` | Indica si tiene dependientes. | Categórico sí/no. |
| `customer.tenure` | Antigüedad del cliente, en meses. | Numérico. |
| `phone.phoneservice` | Suscripción al servicio telefónico. | Categórico sí/no. |
| `phone.multiplelines` | Suscripción a múltiples líneas. | Categórico; puede incluir “no phone service”. |
| `internet.internetservice` | Tipo de servicio de Internet. | Categórico; puede indicar que no tiene Internet. |
| `internet.onlinesecurity` | Suscripción a seguridad en línea. | Categórico. |
| `internet.onlinebackup` | Suscripción a respaldo en línea. | Categórico. |
| `internet.deviceprotection` | Suscripción a protección de dispositivos. | Categórico. |
| `internet.techsupport` | Suscripción a soporte técnico. | Categórico. |
| `internet.streamingtv` | Suscripción a streaming de TV. | Categórico. |
| `internet.streamingmovies` | Suscripción a streaming de películas. | Categórico. |
| `account.contract` | Modalidad/plazo del contrato. | Categórico (mes a mes, uno o dos años). |
| `account.paperlessbilling` | Preferencia de facturación electrónica. | Categórico sí/no. |
| `account.paymentmethod` | Medio de pago. | Categórico. |
| `account.charges.monthly` | Cargo mensual total por los servicios. | Numérico, moneda según fuente. |
| `account.charges.total` | Cargo acumulado total del cliente. | Numérico; cadenas vacías se convierten en faltantes. |

## Transformaciones documentadas

- Los nombres de campo y los valores de texto se normalizan a minúsculas y se recortan espacios exteriores.
- Los cargos totales se convierten con `to_numeric`; datos vacíos o no convertibles permanecen como faltantes y se imputan dentro del pipeline de entrenamiento.
- `churn` queda como entero anulable 0/1. Las filas con objetivo faltante deben excluirse antes de entrenar.
- No asumir que los conteos, faltantes o categorías del PDF coinciden con el archivo local; el notebook imprime el esquema y faltantes observados.
