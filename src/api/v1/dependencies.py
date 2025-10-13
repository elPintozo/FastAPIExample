from datetime import datetime
from typing import Annotated, Optional
from fastapi import Query, Depends, Path
from src.api.v1.services.movie import get_movie_service, MovieService
from src.api.v1.services.oauth2 import get_oauth_service, OAuthService
from src.api.v1.services.token import get_token_service, TokenService
from src.api.v1.services.database_sqlalchemy import SQLAlchemyDatabaseService, get_sqlalchemy_database_service
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer

# OAuth2 scheme
oauth2_schema = OAuth2PasswordBearer(tokenUrl="/api/v1/oauth/token")

# Title Query Parameter
CategoryQuery = Annotated[Optional[str], Query(min_length=3,
                                               max_length=15,
                                               description="Filter movies by category")]

# Year Query Parameter
YearQuery = Annotated[Optional[int], Query(le=datetime.now().year,
                                           description="Filter movies by release year")]

# Rating Query Parameter
RatingQuery = Annotated[Optional[float], Query(ge=0,
                                               le=10,
                                               description="Filter movies by rating")]

# Movie ID Path Parameter
IdPath = Annotated[int, Path(ge=1, description="The ID of the movie")]

TokenHeader = Annotated[Optional[str], Depends(oauth2_schema)]

# OAuth2PasswordRequestForm dependency
FormDataQuery = Annotated[OAuth2PasswordRequestForm, Depends()]

# Dependencies
SQLAlchemyDatabaseServiceDependency = Annotated[SQLAlchemyDatabaseService, Depends(get_sqlalchemy_database_service)]

def create_movie_service(db: SQLAlchemyDatabaseServiceDependency) -> MovieService:
    return get_movie_service(db)

MovieServiceDependency = Annotated[MovieService, Depends(create_movie_service)]
OAuthServiceDependency = Annotated[OAuthService, Depends(get_oauth_service)]
TokenServiceDependency = Annotated[TokenService, Depends(get_token_service)]