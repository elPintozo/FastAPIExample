from src.api.v1.schemas.enums import RoleEnum
from pydantic import BaseModel

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class Payload(BaseModel):
    sub: str  # subject (usuario)
    role: RoleEnum
    email: str
    # exp: int  # expiration time (timestamp)
    # iat: int  # issued at (timestamp)
    # type: str = "access"  # token type