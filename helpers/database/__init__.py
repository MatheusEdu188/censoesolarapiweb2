
import psycopg2
from flask import g

from helpers.application import app
from helpers.enviroment import enviroment


def get_db_config():

    config = {
        "host": enviroment.get("DB_HOST"),
        "port": enviroment.get("DB_PORT"),
        "dbname": enviroment.get("DB_NAME"),
        "user": enviroment.get("DB_USER"),
        "password": enviroment.get("DB_PASSWORD")
    }

    for chave, valor in config.items():
        if not valor:
            raise RuntimeError(f"Variável {chave} não encontrada no .env. TA VAZIO,PAE!!")

    config["port"] = int(config["port"])

    return config


def get_db_connection():

    conn = getattr(g, "_database", None)

    if conn is None or conn.closed:
        try:
            conn = psycopg2.connect(**get_db_config())

        except psycopg2.Error:
            app.logger.exception("Erro ao conectar ao PostgreSQL")
            raise

        g._database = conn

    return conn


@app.teardown_appcontext
def close_connection(exception):

    conn = getattr(g, "_database", None)

    if conn is None:
        return

    if exception is not None and not conn.closed:
        conn.rollback()

    conn.close()
    
