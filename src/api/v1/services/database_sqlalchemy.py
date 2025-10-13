from functools import lru_cache
from contextlib import contextmanager
from sqlalchemy import create_engine, text, Engine
from sqlalchemy.orm import sessionmaker, declarative_base
from src.config.settings import settings

Base = declarative_base()

class SQLAlchemyDatabaseService:
    
    def __init__(self):
        self.engine: Engine = create_engine(
            settings.database_url,
        )

        self.SessionLocal = sessionmaker(
            bind=self.engine,
            autocommit=False,  # ✅ Control manual de commits
            autoflush=False,   # ✅ Control manual de flush
        )
    
    def create_tables(self) -> None:
        """Crear todas las tablas - SQLAlchemy"""
        print("Creating tables...")
        try:
            Base.metadata.create_all(bind=self.engine)
        except Exception as e:
            raise
    
    def drop_tables(self) -> None:
        """Eliminar todas las tablas - SQLAlchemy"""
        try:
            Base.metadata.drop_all(bind=self.engine)
        except Exception as e:
            raise
    
    @contextmanager
    def get_session(self):
        session = self.SessionLocal()
        try:
            yield session
        except Exception as e:
            session.rollback()
            raise
        finally:
            session.close()
    
    def health_check(self) -> bool:
        """Health check con SQLAlchemy"""
        try:
            with self.engine.connect() as connection:
                result = connection.execute(text("SELECT 1 as health_check"))
                row = result.fetchone()
                return row is not None and row[0] == 1
        except Exception as e:
            return False

@lru_cache()
def get_sqlalchemy_database_service() -> SQLAlchemyDatabaseService:
    return SQLAlchemyDatabaseService()