from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import os

# --- Настройка пути для подключения к БД с данными о криптовалюте ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_SQLITE = f"sqlite:///{os.path.join(BASE_DIR, 'crypto.db')}"
DATABASE_URL = os.getenv("DATABASE_URL", DEFAULT_SQLITE)

# --- Для отключения проверки потока в sqlite ---
connect_args = {"check_same_thread": False} if DATABASE_URL.startswith(
    "sqlite") else {}

engine = create_engine(
    DATABASE_URL, connect_args=connect_args, pool_pre_ping=True
)  # pool_pre_ping - проверяет соединение

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
