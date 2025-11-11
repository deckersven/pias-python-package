import sqlalchemy as sql

def create_postgres_engine(username: str, password: str, host: str = "prd-postgres-replica.service.jobrad.org", port: int = 5432, database: str = "leaserad_production"):
    """
    Erstellt eine SQLAlchemy-Engine für eine Verbindung zu einer PostgreSQL-Datenbank.

    :param username: Der Benutzername für die PostgreSQL-Datenbank.
    :param password: Das Passwort für die PostgreSQL-Datenbank.
    :param host: Der Hostname der Datenbank (Standard ist "localhost").
    :param port: Der Port der Datenbank (Standard ist 5432).
    :param database: Der Name der Datenbank (Standard ist "postgres").
    :return: Eine SQLAlchemy-Engine.
    """
    try:
        # Verbindung-URL für PostgreSQL im Format:
        # postgresql://username:password@host:port/database
        connection_url = f"postgresql://{username}:{password}@{host}:{port}/{database}?sslmode=require"
        # engine = sql.create_engine("postgresql://leaserad_ro:QOZnquU4oCFtwRtplA@prd-postgres-replica.service.jobrad.org:5432/leaserad_production?sslmode=require")

        # Erstellen der Engine
        engine = sql.create_engine(connection_url)
        return engine
    except Exception as e:
        # Fehlerbehandlung
        raise ValueError(f"Fehler beim Erstellen der Engine: {e}")


def create_metadata():
    return sql.MetaData()

def create_tabledata(tablename: str, metadata: sql.MetaData, engine: sql.engine.Engine):
    table = sql.Table(tablename, metadata, autoload_with=engine)
    return table



