import os

import psycopg2
from dotenv import load_dotenv

load_dotenv()

def get_db_connection():
    password = os.getenv("DB_PASSWORD")
    if not password:
        raise RuntimeError("A variável de ambiente DB_PASSWORD não foi definida.")

    return psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"),
        database=os.getenv("DB_NAME", "censoescolar"),
        user=os.getenv("DB_USER", "postgres"),
        password=password,
        port=os.getenv("DB_PORT", "5435"),
    )
