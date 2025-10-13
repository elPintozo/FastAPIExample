from pydantic import BaseModel, Field, field_validator
from typing import Optional
from datetime import datetime

class MovieBase(BaseModel):
    title: str = Field(min_length=3, description="The title of the movie", title="Movie Title")
    category: str = Field(min_length=3, description="The category of the movie", title="Movie Category")
    rating: float = Field(description="The rating of the movie", title="Movie Rating", ge=0, le=10)
    year: int = Field(description="The release year of the movie", title="Movie Year", le=datetime.now().year)
    description: str = Field(description="A brief description of the movie", title="Movie Description", max_length=500)

class Movie(MovieBase):
    id: int = Field(description="The unique identifier for the movie", title="Movie ID")
    created_at: datetime = Field(default_factory=datetime.now, description="The creation date of the movie record", title="Creation Date")
    updated_at: datetime = Field(default_factory=datetime.now, description="The last update date of the movie record", title="Last Update Date")

class MovieCreate(MovieBase):
    model_config = {
        "json_schema_extra": {
            "example": {
                "title": "New Movie",
                "category": "Drama",
                "rating": 7.5,
                "year": datetime.now().year,
                "description": "A brief description of the new movie."
            }
        }
    }

    @field_validator("title", mode="after")
    def validate_title(cls, value):
        if value.count('-') > 0:
            raise ValueError("Title must not contain hyphens")
        new_value = value.strip().title()
        return new_value

    @field_validator("category", mode="after")
    def validate_category(cls, value):
        if value.count('-') > 0 or value.count('_') > 0:
            raise ValueError("Category must not contain hyphens or underscores")
        new_value = value.strip().title()
        return new_value

    @field_validator("year", mode="before")
    def validate_year(cls, value):
        if value < 1900:
            raise ValueError("Year must be 1900 or later")
        return value

class MovieUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=3, description="The title of the movie")
    category: Optional[str] = Field(None, min_length=3, description="The category of the movie")
    rating: Optional[float] = Field(None, ge=0, le=10, description="The rating of the movie")
    year: Optional[int] = Field(None, le=datetime.now().year, description="The release year")
    description: Optional[str] = Field(None, max_length=500, description="Movie description")
