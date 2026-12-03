import sqlalchemy as sa

from pathlib import Path
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.engine import Engine

from database.model_base import ModelBase
from config.config import Config

# Diretório database
ROOT_DIR = Path(__file__).resolve().parent.parent

BASE_DIR = ROOT_DIR / "database"

# Arquivo SQLite
SQLITE_PATH = BASE_DIR / Config.sqlite_name

__engine: Engine | None = None

__session_factory: sessionmaker[Session] | None = None

def create_engine() -> Engine :
    """
    Função cria a conexão com o banco de dados
    """
    global __engine

    if __engine is not None:
        return __engine

    if Config.sqlite:
        BASE_DIR.mkdir(parents=True, exist_ok=True)

        database_url = f"sqlite:///{SQLITE_PATH}"

        __engine = sa.create_engine(
            database_url,
            echo=False,
            connect_args={"check_same_thread": False},
        )

    # CONEXÃO COM O POSTGRESQL
    else:
        database_url = sa.engine.URL.create(
            drivername=Config.DB,
            username=Config.DB_USER,
            password=Config.DB_PASSWORD,
            host=Config.DB_HOST,
            port=Config.DB_PORT,
            database=Config.DB_NAME,
        )
        __engine = sa.create_engine(
            database_url,
            echo=False,
        )

    return __engine

def create_session() -> Session:
    """
    função para criar a sessão de conexão ao banco de dados.
    """
    global __session_factory

    if __session_factory is None:
        engine = create_engine()

        __session_factory = sessionmaker(
            bind=engine,
            class_=Session,
            expire_on_commit=False,
        )

    return __session_factory()


def create_tables() -> None:

<<<<<<< HEAD
    import src.models.__all_models

=======
>>>>>>> fb86a21 (atualizacao-connection.py)
    engine = create_engine()

    # Testa a conexão
    with engine.connect() as connection:
        connection.execute(sa.text("SELECT 1"))

<<<<<<< HEAD
=======
    from src.models import __all_models
>>>>>>> fb86a21 (atualizacao-connection.py)
    ModelBase.metadata.create_all(bind=engine)

    print(f"Banco conectado e tabelas verificadas com sucesso! SQLITE={Config.sqlite}")