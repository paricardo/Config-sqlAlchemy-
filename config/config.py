import os
from dotenv import load_dotenv

load_dotenv()

class Config:

    # config sqlite
    sqlite_name = os.getenv("sqlite_name", "db.sqlite3")
    sqlite = os.getenv("SQLITE", "false").lower() == "true"

    DB: str = os.getenv("DB", "postgresql+psycopg2")
    DB_USER = os.getenv("DB_USER")
    DB_PASSWORD = os.getenv("DB_PASSWORD")
    DB_HOST = os.getenv("DB_HOST")
    PORT = os.getenv("DB_PORT")
    DB_NAME = os.getenv("DB_NAME")

    DB_PORT: int | None = int(PORT) if PORT is not None else None
