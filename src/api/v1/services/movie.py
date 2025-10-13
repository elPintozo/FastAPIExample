from typing import List, Optional
from functools import lru_cache
from fastapi import Depends
from src.api.v1.schemas.movie import Movie, MovieCreate, MovieUpdate
from src.repositories.movie import get_movie_sqlalchemy_repository, MovieSQLAlchemyRepository

class MovieService:

    def __init__(self, db):
        self.repository: MovieSQLAlchemyRepository = get_movie_sqlalchemy_repository(db)

    def create_movie(self, movie: MovieCreate) -> Movie:
        try:
            movie_data = movie.model_dump()
            movie_dict = self.repository.create_movie(movie_data)  # Dict, no SQLAlchemy object
            return Movie(**movie_dict)
        except Exception as e:
            print(f"Error creating movie: {e}")
            raise

    def get_movies(self, category: Optional[str], year: Optional[int], rating: Optional[float]) -> List[Movie]:
        """Retrieve movies, optionally filtered by category, year, or rating."""
        # final_list = self._movies
        # if category:
        #     final_list = [m for m in final_list if m.category.lower() == category.lower()]
        # if year:
        #     final_list = [m for m in final_list if m.year == year]
        # if rating:
        #     final_list = [m for m in final_list if m.rating >= rating]
        # return final_list
        ...

    def get_movie_by_id(self, movie_id: int) -> Optional[Movie]:
        # for movie in self._movies:
        #     if movie.id == movie_id:
        #         return movie
        # return None
        ...

    def update_movie(self, movie_id: int, movie_update: MovieUpdate) -> Optional[Movie]:
        # movie = self.get_movie_by_id(movie_id)
        # if movie:
        #     update_data = movie_update.model_dump(exclude_unset=True)
        #     for field, value in update_data.items():
        #         setattr(movie, field, value)
        #     return movie
        # return None
        ...

    def delete_movie(self, movie_id: int) -> Optional[Movie]:
        # movie = self.get_movie_by_id(movie_id)
        # if movie:
        #     self._movies.remove(movie)
        #     return movie
        # return None
        ...

@lru_cache()
def get_movie_service(db) -> MovieService:
    return MovieService(db)