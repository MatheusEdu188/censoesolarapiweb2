<<<<<<< HEAD
import argparse
import csv
from decimal import Decimal, InvalidOperation
from pathlib import Path

import ijson
import psycopg2
from psycopg2.extras import execute_values

from helpers.database import get_db_config


ROOT = Path(__file__).resolve().parent
SCHEMA_FILE = ROOT / "db" / "schema.sql"
DATA_COLUMNS = (
    "no_entidade",
    "co_entidade",
    "no_uf",
    "sg_uf",
    "co_uf",
    "no_municipio",
    "co_municipio",
    "no_mesorregiao",
    "co_mesorregiao",
    "no_microrregiao",
    "co_microrregiao",
    "nu_ano_censo",
    "no_regiao",
    "co_regiao",
    "qt_mat_bas",
    "qt_mat_inf",
    "qt_mat_fund",
    "qt_mat_med",
    "qt_mat_prof",
    "qt_mat_eja",
    "qt_mat_esp",
)
REQUIRED_TEXT_FIELDS = ("no_entidade", "no_uf", "sg_uf", "no_municipio")
REQUIRED_INTEGER_FIELDS = (
    "co_entidade",
    "co_uf",
    "co_municipio",
    "nu_ano_censo",
)
OPTIONAL_INTEGER_FIELDS = (
    "co_mesorregiao",
    "co_microrregiao",
    "co_regiao",
)
DEFAULT_ZERO_FIELDS = (
    "qt_mat_bas",
    "qt_mat_inf",
    "qt_mat_fund",
    "qt_mat_med",
    "qt_mat_prof",
    "qt_mat_eja",
    "qt_mat_esp",
)


def _read_source(path):
    if path.suffix.lower() == ".json":
        with path.open("rb") as source:
            yield from ijson.items(source, "item")
        return

    if path.suffix.lower() == ".csv":
        with path.open(encoding="utf-8-sig", newline="") as source:
            sample = source.read(4096)
            source.seek(0)
            try:
                dialect = csv.Sniffer().sniff(sample, delimiters=",;\t|")
            except csv.Error:
                dialect = csv.excel
            yield from csv.DictReader(source, dialect=dialect)
        return

    raise ValueError("Formato não suportado. Use um arquivo CSV ou JSON.")


def _integer(value, field, *, required=False, default=None):
    if value is None or (isinstance(value, str) and not value.strip()):
        if default is not None:
            return default
        if required:
            raise ValueError(f"O campo obrigatório '{field}' está vazio.")
        return None

    try:
        number = Decimal(str(value).strip())
    except InvalidOperation as error:
        raise ValueError(f"O campo '{field}' deve ser um número inteiro.") from error

    if number != number.to_integral_value():
        raise ValueError(f"O campo '{field}' deve ser um número inteiro.")
    return int(number)


def _record_values(record, row_number):
    if not isinstance(record, dict):
        raise ValueError(f"Registro {row_number} não é um objeto.")

    values = {}
    for field in REQUIRED_TEXT_FIELDS:
        value = record.get(field)
        if value is None or not str(value).strip():
            raise ValueError(f"Registro {row_number}: '{field}' é obrigatório.")
        values[field] = str(value).strip()

    for field in REQUIRED_INTEGER_FIELDS:
        values[field] = _integer(record.get(field), field, required=True)
    for field in OPTIONAL_INTEGER_FIELDS:
        values[field] = _integer(record.get(field), field)
    for field in DEFAULT_ZERO_FIELDS:
        values[field] = _integer(record.get(field), field, default=0)

    for field in ("no_mesorregiao", "no_microrregiao", "no_regiao"):
        value = record.get(field)
        values[field] = str(value).strip() if value is not None and str(value).strip() else None

    return tuple(values.get(field) for field in DATA_COLUMNS)


def _insert_batch(cursor, records):
    statement = """
        INSERT INTO tb_instituicao_ensino (
            no_entidade, co_entidade, no_uf, sg_uf, co_uf,
            no_municipio, co_municipio, no_mesorregiao, co_mesorregiao,
            no_microrregiao, co_microrregiao, nu_ano_censo, no_regiao, co_regiao,
            qt_mat_bas, qt_mat_inf, qt_mat_fund, qt_mat_med, qt_mat_prof,
            qt_mat_eja, qt_mat_esp
        ) VALUES %s
        ON CONFLICT (co_entidade) DO NOTHING
        RETURNING co_entidade
    """
    inserted = execute_values(
        cursor,
        statement,
        records,
        page_size=1000,
        fetch=True,
    )
    return len(inserted)


def initialize_database(data_file=None):
    with SCHEMA_FILE.open(encoding="utf-8") as schema:
        schema_sql = schema.read()

    source_path = Path(data_file).expanduser().resolve() if data_file else None
    if source_path is not None and not source_path.is_file():
        raise FileNotFoundError(f"Arquivo de dados não encontrado: {source_path}")

    connection = psycopg2.connect(**get_db_config())
    try:
        with connection:
            with connection.cursor() as cursor:
                cursor.execute(schema_sql)
                total_source = 0
                total_inserted = 0

                if source_path is not None:
                    batch = []
                    for row_number, record in enumerate(_read_source(source_path), start=1):
                        batch.append(_record_values(record, row_number))
                        if len(batch) == 1000:
                            total_source += len(batch)
                            total_inserted += _insert_batch(cursor, batch)
                            batch.clear()

                    if batch:
                        total_source += len(batch)
                        total_inserted += _insert_batch(cursor, batch)

                cursor.execute("SELECT COUNT(*) FROM tb_instituicao_ensino")
                database_count = cursor.fetchone()[0]
    finally:
        connection.close()

    print("Schema PostgreSQL inicializado.")
    print(f"Total na tabela tb_instituicao_ensino: {database_count}")
    if source_path is None:
        print("Carga não executada: informe --data-file com a fonte original.")
    else:
        print(f"Registros lidos da fonte: {total_source}")
        print(f"Registros inseridos: {total_inserted}")
        print(f"Registros ignorados por co_entidade duplicado: {total_source - total_inserted}")


def main():
    parser = argparse.ArgumentParser(description="Inicializa o schema PostgreSQL do CensoEscolarAPI.")
    parser.add_argument(
        "--data-file",
        help="Arquivo CSV ou JSON da fonte original para carga idempotente.",
    )
    args = parser.parse_args()
    initialize_database(args.data_file)


if __name__ == "__main__":
    main()
=======
import sqlite3

connection = None

try:
    connection = sqlite3.connect('./censoescolar.db')
    
    with open('./db/schema.sql') as file:
        connection.executescript(file.read())
        
except sqlite3.Error as e:
    print(f"SQLite throws a Exception: {e}")

finally:
    if connection is not None:    
        connection.close()



  


>>>>>>> ef06060 (feat: initial commit)
