from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from .config import settings

DATABASE_URL = f'postgresql://{settings.database_username}:{
    settings.database_password}@{settings.database_hostname}:{
        settings.database_port}/{settings.database_name}'

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


'''
import time
import psycopg2
from psycopg2 import RealDictCursor
while True:
    try:
        conn = psycopg2.connect(
            host = 'localhost',
            database = 'postgres',
            user = 'postgres',
            password = 'root',
            port = '5432', cursor_factory= RealDictCursor
        )
        cursor = conn.cursor()
        print("Соединение с базой данных успешно установлено")
        break
    except Exception as e:
        print(f"Ошибка при подключении к базе данных: {e}")
        time.sleep(2)
'''