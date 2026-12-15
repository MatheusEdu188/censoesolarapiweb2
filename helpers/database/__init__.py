import psycopg2
from flask import g

from helpers.application import app
from helpers.enviroment import enviroment

from helpers.loggers import logger

from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.engine import URL

DB_HOST = enviroment.get("DB_HOST")
DB_PASSWORD = enviroment.get("DB_PASSWORD")
DB_USER = enviroment.get("DB_USER")
DB_PORT = enviroment.get("DB_PORT")
DB_NAME = enviroment.get("DB_NAME")


class Base(DeclarativeBase):
    pass
    
db = SQLAlchemy(model_class=Base)

app.config["SQLALCHEMY_DATABASE_URI"] = (
    enviroment.get("DATABASE_URL") or URL.create("postgresql+psycopg2", username=DB_USER or "postgres", password=DB_PASSWORD, host=DB_HOST or "localhost", port=int(DB_PORT or 5432), database=DB_NAME or "censoescolar")
)

# Inicializa a extensão
db.init_app(app)

def get_db_connection():

    conn = getattr(g, "_database", None)

    if conn is None or conn.closed:
        try:
            conn = psycopg2.connect(
                f"host={DB_HOST} "
                f"dbname={DB_NAME} "
                f"user={DB_USER} "
                f"password={DB_PASSWORD} "
                f"port={DB_PORT}"
            )
            g._database = conn

        except psycopg2.Error:
            logger.error("erro ao conectar ao banco")
            raise

    return conn

@app.teardown_appcontext
def close_db_connection(exception=None):

    conn = g.pop("_database", None)

    if conn is not None and not conn.closed:
        try:
            if exception is not None:
                conn.rollback()

        finally:
            conn.close()