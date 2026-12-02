# ROTEIRO PARA CONFIGURA O SQLALCHEMY

## PRIMEIRO CRIAMOS TRÊS DIRETORIOS E DOIS ARQUIVOS NA RAIZ

### DIRETORIO DATABASE
- #### Neste diretorio fica o arquivo model_base.py com configurações padrões das models
- #### também fica o diretorio das migrations
- #### se caso você estiver usando o sqlite3 o arquivo ficar aqui também

### DIRETORIO CONFIG
- #### config.py fica todos tipo de configurações do seu projeto. e aqui fica a primeira conexão com o .env

- #### connection.py fica todas as configurações do seu sqlalchemy criação da engine, da session e do caminho do arquivo sqlite

### DIRETORIO MODELS dentro do DIRETORIO SRC
- #### Aqui fica todas as models do seu projeto.

### E ainda na raiz um Arquivo main ou run para dar start no seu projeto.
- #### main.py ou run.py para Rodar o projeto

# Primeira parte downloads pacotes
```
    pip install sqlalchemy # ira importa o sqlalchemy
    pip install psycopg2-binary # somente se você for trabalhar com o postgres
    pip install dotenv # para ter acesso ao arquivo .env
```

### ATENÇÃO se caso você for trabalhar com outro banco como mariadb/mysql ou outros terá que fazer uma breve alteração no arquivo connection e .env, mas nada muito complicado.

# Segunda parte configuração inicial do arquivo model_base.py dentro do diretorio database

```python
    from sqlalchemy.orm import DeclarativeBase

    class ModelBase(DeclarativeBase):
        ...
```

# Terceira parte aquivo config dentro do diretorio config

```python
    import os
    from dotenv import load_dotenv

    load_dotenv()

    class Config:

        # config sqlite
        sqlite_name = os.getenv("sqlite_name", "db.sqlite3")
        sqlite = bool(os.getenv("sqlite"))

        DB: str = os.getenv("DB", "postgresql+psycopg2")
        DB_USER = os.getenv("DB_USER")
        DB_PASSWORD = os.getenv("DB_PASSWORD")
        DB_HOST = os.getenv("DB_HOST")
        PORT = os.getenv("DB_PORT")
        DB_NAME = os.getenv("DB_NAME")

        DB_PORT: int | None = int(PORT) if PORT is not None else None

```

# Agora no arquivo connection.py dentro do diretorio config

### aqui temos todas as importações do arquivo connection

```python
    import sqlalchemy as sa

    from sqlalchemy.orm import Session, sessionmake
    from sqlalchemy.engine import Engine
    from pathlib import Path

    from database.model_base import ModelBase
    from config.config import Config
```

### configuração do sqlite3

```python
    # Diretório database
    ROOT_DIR = Path(__file__).resolve().parent.parent

    BASE_DIR = ROOT_DIR / "database"

    # Arquivo SQLite
    SQLITE_PATH = BASE_DIR / Config.sqlite_name 
    
    # no Config.sqlite_name esta o nome que você colocou no .env para seu arquivo do sqlite
```

### criação da variavel global da engine e session

```python
    __engine: Engine | None = None
    
    __session_factory: sessionmaker[Session] | None = None
``` 

### criação da função da engine de conexão com o banco

```python
    def create_engine(sqlite: bool = False) -> Engine:
        """
        Função que cria a conexão com o banco de dados
        """

        global __engine

        if __engine is not None:
            return __engine

        if sqlite:
            BASE_DIR.mkdir(parents=True, exist_ok=True)

            database_url = f"sqlite:///{SQLITE_PATH}"

            __engine = sa.create_engine(
                database_url,
                echo=False,
                connect_args={"check_same_thread": False}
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

        import src.models.__all_models

        engine = create_engine(sqlite=Config.sqlite)

        # Testa a conexão
        with engine.connect() as connection:
            connection.execute(sa.text("SELECT 1"))

        ModelBase.metadata.create_all(bind=engine)

        print("Banco conectado e tabelas verificadas com sucesso!")
```


# criando arquivo main.py ou run.py para start

```python
    from config.connection import create_tables


    if __name__=='__main__':
        create_tables()

```