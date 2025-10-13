from functools import lru_cache
from typing import List, Optional, Dict, Any
from sqlalchemy import and_, or_, desc
from src.models.movie import MovieSQLAlchemy
from src.api.v1.services.database_sqlalchemy import SQLAlchemyDatabaseService

class MovieSQLAlchemyRepository:
    def __init__(self, db_service: SQLAlchemyDatabaseService):
        self.db_service = db_service
    
    def create_movie(self, movie_data: dict) -> Dict[str, Any]:
        try:
            with self.db_service.get_session() as session:
                movie = MovieSQLAlchemy(**movie_data)
                session.add(movie)
                session.commit()
                session.refresh(movie)
                return movie.to_dict()
        except Exception as e:
            raise e
    
    def get_movie_by_id(self, movie_id: int) -> Optional[MovieSQLAlchemy]:
        with self.db_service.get_session() as session:
            return session.query(MovieSQLAlchemy).filter(MovieSQLAlchemy.id == movie_id).first()
    
    def get_movies(self, skip: int = 0, limit: int = 100) -> List[MovieSQLAlchemy]:
        with self.db_service.get_session() as session:
            return session.query(MovieSQLAlchemy)\
                         .filter(MovieSQLAlchemy.is_active == True)\
                         .offset(skip)\
                         .limit(limit)\
                         .all()
    
    def search_movies(self, search_term: str) -> List[MovieSQLAlchemy]:
        with self.db_service.get_session() as session:
            return session.query(MovieSQLAlchemy)\
                         .filter(
                             and_(
                                 MovieSQLAlchemy.is_active == True,
                                 or_(
                                     MovieSQLAlchemy.title.ilike(f"%{search_term}%"),
                                     MovieSQLAlchemy.description.ilike(f"%{search_term}%")
                                 )
                             )
                         )\
                         .order_by(desc(MovieSQLAlchemy.rating))\
                         .all()
    
    def get_movies_by_category(self, category: str) -> List[MovieSQLAlchemy]:
        with self.db_service.get_session() as session:
            return session.query(MovieSQLAlchemy)\
                         .filter(
                             and_(
                                 MovieSQLAlchemy.category.ilike(f"%{category}%"),
                                 MovieSQLAlchemy.is_active == True
                             )
                         )\
                         .order_by(desc(MovieSQLAlchemy.rating))\
                         .all()
    
    def update_movie(self, movie_id: int, movie_data: dict) -> Optional[MovieSQLAlchemy]:
        with self.db_service.get_session() as session:
            movie = session.query(MovieSQLAlchemy).filter(MovieSQLAlchemy.id == movie_id).first()
            if movie:
                for key, value in movie_data.items():
                    if hasattr(movie, key):
                        setattr(movie, key, value)
                # session.commit() automático por get_session()
                session.refresh(movie)
                return movie
            return None
    
    def delete_movie(self, movie_id: int) -> bool:
        with self.db_service.get_session() as session:
            movie = session.query(MovieSQLAlchemy).filter(MovieSQLAlchemy.id == movie_id).first()
            if movie:
                movie.is_active = False  # Soft delete
                # session.commit() automático por get_session()
                return True
            return False
    
    def get_movie_count(self) -> int:
        with self.db_service.get_session() as session:
            return session.query(MovieSQLAlchemy).filter(MovieSQLAlchemy.is_active == True).count()

@lru_cache()
def get_movie_sqlalchemy_repository(db_service) -> MovieSQLAlchemyRepository:
    return MovieSQLAlchemyRepository(db_service)