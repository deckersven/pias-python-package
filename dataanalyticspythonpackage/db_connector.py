import os
import sqlalchemy as sql
from dotenv import load_dotenv
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import serialization

def create_snowflake_engine(echo: bool = False):
    """
    Erstellt eine SQLAlchemy-Engine für Snowflake aus Umgebungsvariablen.

    Lädt automatisch eine `.env`-Datei aus dem aktuellen Arbeitsverzeichnis
    (oder einem übergeordneten Verzeichnis). Erwartete Variablen:

        DBT_SNOWFLAKE_ACCOUNT, DBT_SNOWFLAKE_USER, DBT_SNOWFLAKE_DB,
        DBT_SNOWFLAKE_SCHEMA, DBT_SNOWFLAKE_WH, DBT_SNOWFLAKE_ROLE,
        DBT_SNOWFLAKE_PK_PATH, DBT_SNOWFLAKE_PK_PASSPHRASE

    :param echo: SQLAlchemy echo-Flag (gibt alle SQL-Statements aus).
    :return: Eine SQLAlchemy-Engine.
    """
    load_dotenv()

    account    = os.getenv("DBT_SNOWFLAKE_ACCOUNT")
    user       = os.getenv("DBT_SNOWFLAKE_USER")
    database   = os.getenv("DBT_SNOWFLAKE_DB")
    schema     = os.getenv("DBT_SNOWFLAKE_SCHEMA")
    warehouse  = os.getenv("DBT_SNOWFLAKE_WH")
    role       = os.getenv("DBT_SNOWFLAKE_ROLE")
    pk_path    = os.getenv("DBT_SNOWFLAKE_PK_PATH")
    pk_passphrase = os.getenv("DBT_SNOWFLAKE_PK_PASSPHRASE")

    if not all([account, user, database]):
        raise ValueError("DBT_SNOWFLAKE_ACCOUNT, DBT_SNOWFLAKE_USER und DBT_SNOWFLAKE_DB müssen gesetzt sein")

    if pk_path is None:
        raise ValueError("DBT_SNOWFLAKE_PK_PATH muss gesetzt sein")

    # Private Key laden
    with open(pk_path, "rb") as key_file:
        private_key = serialization.load_pem_private_key(
            key_file.read(),
            password=pk_passphrase.encode() if pk_passphrase else None,
            backend=default_backend()
        )

    private_key_bytes = private_key.private_bytes(
        encoding=serialization.Encoding.DER,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption()
    )

    url = f"snowflake://{user}@{account}/{database}/{schema}?warehouse={warehouse}&role={role}"

    return sql.create_engine(
        url,
        connect_args={"private_key": private_key_bytes},
        echo=echo
    )


def create_postgres_engine(echo: bool = False):
    """
    Erstellt eine SQLAlchemy-Engine für PostgreSQL aus Umgebungsvariablen.

    Lädt automatisch eine `.env`-Datei aus dem aktuellen Arbeitsverzeichnis
    (oder einem übergeordneten Verzeichnis). Erwartete Variablen:

        DB_USER, DB_PASSWORD, DB_HOST, DB_PORT, DB_NAME, DB_SSLMODE

    :param echo: SQLAlchemy echo-Flag (gibt alle SQL-Statements aus).
    :return: Eine SQLAlchemy-Engine.
    """
    load_dotenv()

    user = os.getenv("DB_USER")
    password = os.getenv("DB_PASSWORD")
    host = os.getenv("DB_HOST", "localhost")
    port = int(os.getenv("DB_PORT", 5432))
    database = os.getenv("DB_NAME")
    sslmode = os.getenv("DB_SSLMODE")

    if database is None:
        raise ValueError("DB_NAME muss in der .env gesetzt sein")

    url = f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{database}"
    if sslmode:
        url += f"?sslmode={sslmode}"

    return sql.create_engine(url, echo=echo)


def create_metadata():
    return sql.MetaData()


def create_tabledata(tablename: str, metadata: sql.MetaData, engine: sql.engine.Engine):
    table = sql.Table(tablename, metadata, autoload_with=engine)
    return table
