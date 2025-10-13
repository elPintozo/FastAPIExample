from typing import List
from typing import Dict, Any
from fastapi import HTTPException, status, APIRouter
from src.api.v1.schemas.movie import Movie, MovieCreate, MovieUpdate
from src.api.v1.dependencies import (
    CategoryQuery,
    YearQuery,
    RatingQuery,
    IdPath,
    MovieServiceDependency
)

movie_router = APIRouter()

@movie_router.get("/",
         response_model=List[Movie],
         status_code=status.HTTP_200_OK,
         response_description="List of movies, optionally filtered by category, year, or rating",
         tags=["movies"])
def get_movies(movie_service: MovieServiceDependency,
               category: CategoryQuery = None,
               year: YearQuery = None,
               rating: RatingQuery = None) -> List[Movie]:
    try:
        return movie_service.get_movies(category, year, rating)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

@movie_router.get("/{id}",
         response_model=Movie,
         status_code=status.HTTP_200_OK,
         response_description="Get a movie by its ID",
         tags=["movies"])
def get_movie(id: IdPath, movie_service: MovieServiceDependency) -> Movie:
    try:
        movie = movie_service.get_movie_by_id(id)
        if not movie:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Movie not found")
        return movie
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

@movie_router.post("/",
          response_model=Movie,
          status_code=status.HTTP_201_CREATED,
          response_description="The created movie",
          tags=["movies"])
def create_movie(movie: MovieCreate, movie_service: MovieServiceDependency) -> Movie:
    try:
        return movie_service.create_movie(movie)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

@movie_router.put("/{id}",
         response_model=Movie,
         status_code=status.HTTP_200_OK,
         response_description="The updated movie",
         tags=["movies"])
def update_movie(movie: MovieUpdate, id: IdPath, movie_service: MovieServiceDependency) -> Movie:
    movie_updated = movie_service.update_movie(id, movie)
    if not movie_updated:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Movie not found")
    return movie_updated

@movie_router.delete("/{id}",
            response_model=Dict[str, Any],
            status_code=status.HTTP_200_OK,
            response_description="Confirmation of movie deletion",
            tags=["movies"])
def delete_movie(id: IdPath, movie_service: MovieServiceDependency) -> Dict[str, Any]:
    try:
        deleted = movie_service.delete_movie(id)
        if not deleted:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Movie not found")
        return {"message": "Movie deleted successfully", "deleted_movie": deleted.model_dump()}
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))