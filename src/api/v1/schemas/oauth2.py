from src.api.v1.schemas.enums import RoleEnum
from pydantic import BaseModel

class User(BaseModel):
    username: str
    password: str
    email: str
    role: RoleEnum
    is_active: bool = True

class UsersForAdmin(BaseModel):
    username: str
    email: str
    role: RoleEnum
    is_active: bool

class UsersForUser(BaseModel):
    username: str
    email: str
    role: RoleEnum

class UsersForGuest(BaseModel):
    username: str
    email: str

