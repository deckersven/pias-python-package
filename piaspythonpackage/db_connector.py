import os
import sqlalchemy as sql
from dotenv import load_dotenv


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
