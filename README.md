# TC-03 · SQL y bases de datos

Práctica individual de AI Engineering.

## Entorno local

Desde la raíz del proyecto en macOS, con Python 3.12 instalado, ejecuta

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

En VS Code, abre la carpeta del proyecto con las extensiones Python y Jupyter. Selecciona `.venv` como kernel y ejecuta las celdas en orden.

## Parte 1 · SQL Murder Mystery

El [cuaderno de investigación](parte_1_sql_murder_mystery/investigacion.ipynb) consulta en modo de solo lectura la copia local de SQLite incluida en el proyecto. El punto de partida es un asesinato ocurrido en SQL City el 15 de enero de 2018.

Las ocho consultas se han contrastado con el intérprete web. Tanto el juego como la copia local confirman las dos respuestas.

Juego y datos de [SQL Murder Mystery](https://mystery.knightlab.com/), de Joon Park y Cathy He.

## Parte 2 · Nexo Tech

Tienda de electrónica con ventas en Europa. El [diagrama](parte_2_modelo_bigquery/docs/er_diagram.png) resume las siete tablas. Las [decisiones de diseño](parte_2_modelo_bigquery/docs/normalizacion.md) explican las relaciones y la normalización.

### Prueba local

Abre el segundo cuaderno y ejecuta hasta las comprobaciones previas a la carga. No requiere cuenta de Google. Se generan 500 clientes, 70 productos, 2.000 pedidos, 4.500 líneas, un pago por pedido y reseñas para el 35 % de las líneas entregadas.

### Ejecución en BigQuery

Usa un proyecto con la API de BigQuery habilitada y permisos para ejecutar consultas y crear el dataset y las tablas. Copia `.env.example` a `.env` y completa el identificador de proyecto, un nombre de dataset nuevo (por ejemplo `nexo_tech`) y la ruta local de la clave de servicio en `credentials/`. Mantén ambos fuera de Git. La ubicación configurada es EU.

Ejecuta los [cuadernos](parte_2_modelo_bigquery/notebooks) en orden desde VS Code.

1. `01_setup_bigquery` crea el dataset y las tablas a partir de `modelo.py`.
2. `02_generate_data` genera y valida los datos antes de cargarlos. La carga requiere tablas vacías. Si se interrumpe, comprueba qué tablas se cargaron antes de repetirla con un dataset nuevo.
3. `03_queries_verification` consulta ventas, unidades entregadas, captación de clientes, margen bruto y valoraciones.

### Resultados de la simulación

La carga en BigQuery incluyó 500 clientes, 7 categorías, 70 productos, 2.000 pedidos, 4.500 líneas, 2.000 pagos y 1.376 valoraciones. Los importes de los 2.000 pagos coincidieron con la suma de las líneas de cada pedido tras aplicar los descuentos.

Informática obtuvo el mayor margen bruto en pedidos entregados (187.626 €). El Móvil NX-8 encabezó la clasificación por unidades entregadas (101). Las cifras corresponden a datos ficticios.

Los tres cuadernos incluyen las salidas de la ejecución. Para consultar la carga existente basta con ejecutar el tercero. En BigQuery Sandbox las tablas caducan a los 60 días.
