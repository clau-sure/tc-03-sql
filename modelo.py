"""Esquema y conexión de Nexo Tech."""
from pathlib import Path
import os
import re

from dotenv import load_dotenv
from google.cloud import bigquery

TABLES = {'customers': {'customer_id': 'INT64',
               'full_name': 'STRING',
               'email': 'STRING',
               'country': 'STRING',
               'city': 'STRING',
               'channel': 'STRING',
               'registered_on': 'DATE'},
 'categories': {'category_id': 'INT64',
                'name': 'STRING',
                'description': 'STRING'},
 'products': {'product_id': 'INT64',
              'category_id': 'INT64',
              'name': 'STRING',
              'price': 'NUMERIC',
              'cost': 'NUMERIC',
              'stock': 'INT64',
              'active': 'BOOL'},
 'orders': {'order_id': 'INT64',
            'customer_id': 'INT64',
            'status': 'STRING',
            'ordered_on': 'DATE',
            'shipped_on': 'DATE?',
            'delivered_on': 'DATE?',
            'street': 'STRING',
            'postal_code': 'STRING',
            'city': 'STRING',
            'country': 'STRING'},
 'order_items': {'order_id': 'INT64',
                 'product_id': 'INT64',
                 'quantity': 'INT64',
                 'unit_price': 'NUMERIC',
                 'unit_cost': 'NUMERIC',
                 'discount': 'NUMERIC'},
 'payments': {'order_id': 'INT64',
              'method': 'STRING',
              'status': 'STRING',
              'amount': 'NUMERIC',
              'attempted_on': 'DATE'},
 'reviews': {'order_id': 'INT64',
             'product_id': 'INT64',
             'rating': 'INT64',
             'comment': 'STRING?',
             'reviewed_on': 'DATE'}}
KEYS = {'categories': ['category_id'],
 'customers': ['customer_id'],
 'order_items': ['order_id', 'product_id'],
 'orders': ['order_id'],
 'payments': ['order_id'],
 'products': ['product_id'],
 'reviews': ['order_id', 'product_id']}
REFERENCES = {'order_items': ['orders', 'products'],
 'orders': ['customers'],
 'payments': ['orders'],
 'products': ['categories'],
 'reviews': ['order_items']}

def connect():
    root = Path(__file__).parent
    load_dotenv(root / ".env", override=True)
    project = os.getenv("GCP_PROJECT_ID", "")
    dataset = os.getenv("BQ_DATASET_ID", "")
    if not re.fullmatch(r"[a-z0-9-]+", project) or not re.fullmatch(r"[a-zA-Z0-9_]+", dataset):
        raise ValueError("Revisa el proyecto y el dataset en .env")
    key = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")
    if key:
        path = root / key
        if not path.is_file():
            raise FileNotFoundError("Revisa la ruta GOOGLE_APPLICATION_CREDENTIALS de .env")
        return bigquery.Client.from_service_account_json(
            str(path), project=project, location="EU"
        ), f"{project}.{dataset}"
    return bigquery.Client(project=project, location="EU"), f"{project}.{dataset}"


def ddl(dataset, table):
    columns = []
    for field, kind in TABLES[table].items():
        required = "" if kind.endswith("?") else " NOT NULL"
        columns.append(f"{field} {kind.rstrip('?')}{required}")
    pk = ", ".join(KEYS[table])
    columns.append(f"PRIMARY KEY ({pk}) NOT ENFORCED")
    for parent in REFERENCES.get(table, []):
        fk = ", ".join(KEYS[parent])
        columns.append(f"FOREIGN KEY ({fk}) REFERENCES `{dataset}.{parent}` ({fk}) NOT ENFORCED")
    return f"CREATE TABLE IF NOT EXISTS `{dataset}.{table}` (" + ", ".join(columns) + ")"
