
from typing import Optional
from functools import lru_cache

import jwt
from src.api.v1.schemas.oauth2 import User
from src.api.v1.schemas.token import Token, Payload

SECRET_KEY = "your-secret-key-here"  # En producción usar env variable
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

class TokenService:
    """Servicio dedicado para manejo de tokens JWT"""
    
    def __init__(self):
        self.secret_key = SECRET_KEY
        self.algorithm = ALGORITHM
        self.expire_minutes = ACCESS_TOKEN_EXPIRE_MINUTES
    
    def encode_token(self, user: User) -> Token:
        """Generar JWT token"""
        # Crear payload del token
        payload = {
            "sub": user.username,  # subject (usuario)
            "role": user.role,
            "email": user.email,
        }
        
        # Generar token
        token = jwt.encode(payload, self.secret_key, algorithm=self.algorithm)
        return Token(access_token=token, token_type="bearer")

    def decode_token(self, token: str | None) -> Optional[Payload]:
        """Decodificar y validar JWT token"""

        if token is None:
            return None

        try:
            payload = jwt.decode(
                token, 
                self.secret_key, 
                algorithms=[self.algorithm]
            )
            return Payload(**payload)
        except jwt.ExpiredSignatureError:
            print("Token has expired")
            raise jwt.ExpiredSignatureError("Token has expired")
        except jwt.InvalidTokenError:
            print("Invalid token")
            raise jwt.InvalidTokenError("Invalid token")
        except Exception as e:
            print(f"Token decode error: {e}")
            return None
    
    def is_token_valid(self, token: str) -> bool:
        """Verificar si token es válido"""
        payload = self.decode_token(token)
        return payload is not None

@lru_cache()
def get_token_service() -> TokenService:
    return TokenService()

