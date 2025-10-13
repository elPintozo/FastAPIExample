from functools import lru_cache
from typing import Optional, List
from src.api.v1.schemas.oauth2 import User, UsersForAdmin, UsersForUser, UsersForGuest
from src.api.v1.schemas.enums import RoleEnum

class OAuthService:
    def __init__(self) -> None:
        self.users = [
            User(username="user1", password="password1", email="user1@example.com", role=RoleEnum.ADMIN, is_active=True),
            User(username="user2", password="password2", email="user2@example.com", role=RoleEnum.USER, is_active=True),
            User(username="user3", password="password3", email="user3@example.com", role=RoleEnum.USER, is_active=False),
            User(username="user4", password="password4", email="user4@example.com", role=RoleEnum.GUEST, is_active=True)
        ]
    
    def authenticate_user(self, username: str, password: str) -> User | None:
        for user in self.users:
            if user.username == username and user.password == password:
                return user
        return None
    
    def get_users_by_username(self, username: str) -> Optional[User]:
        for user in self.users:
            if user.username == username:
                return user
        return None

    def get_user_by_email(self, email: str) -> Optional[User]:
        for user in self.users:
            if user.email == email:
                return user
        return None

    def get_users(self, role: RoleEnum) -> List[UsersForAdmin | UsersForUser | UsersForGuest]:
        if role == RoleEnum.ADMIN:
            return [UsersForAdmin(**user.dict()) for user in self.users]
        if role == RoleEnum.USER:
            return [UsersForUser(**user.dict()) for user in self.users if user.role == role]
        return [UsersForGuest(**user.dict()) for user in self.users if user.role == role]

    def is_user_active(self, user: User) -> bool:
        """Verificar si usuario está activo"""
        return user.is_active

    def validate_user_from_token(self, token_payload: dict) -> Optional[User]:
        """Validar usuario a partir del payload del token"""
        if not token_payload:
            return None
        
        username = token_payload.get("sub")
        if not username:
            return None
        
        # 1. Verificar que el usuario existe en tu sistema
        user = self.get_users_by_username(username)
        if not user:
            print(f"User {username} not found in database")
            return None
        
        # 2. Verificar que el usuario está activo
        if not self.is_user_active(user):
            print(f"User {username} is not active")
            return None
        
        # 3. Validar que los datos del token siguen siendo correctos
        if user.email != token_payload.get("email"):
            print(f"User {username} email changed, token invalid")
            return None
        
        if user.role != token_payload.get("role") or user.role not in RoleEnum:
            print(f"User {username} role changed, token invalid")
            return None
        
        return user

@lru_cache()
def get_oauth_service() -> OAuthService:
    return OAuthService()