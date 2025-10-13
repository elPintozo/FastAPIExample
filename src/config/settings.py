import os
from pydantic import Field
from pydantic_settings import BaseSettings
from enum import Enum
from typing import List
from dotenv import load_dotenv

load_dotenv()

class Environment(str, Enum):
    DEVELOPMENT = "development"
    STAGING = "staging"
    PRODUCTION = "production"

class Settings(BaseSettings):
    """Configuración principal de la aplicación"""
    
    # Configuración de ambiente
    environment: Environment = Environment.DEVELOPMENT if os.getenv("ENVIRONMENT", "development") == "development" else Environment.PRODUCTION
    debug: bool = os.getenv("DEBUG", "true").lower() in ("true", "1", "yes")
    
    # Configuración de la API
    app_name: str = os.getenv("APP_NAME", "FastAPI OAuth2 API")
    app_version: str = os.getenv("APP_VERSION", "0.1.0")
    api_prefix: str = os.getenv("API_PREFIX", "/api")
    
    # Configuración de JWT
    secret_key: str = os.getenv("SECRET_KEY", "your-secret-key")
    algorithm: str = os.getenv("JWT_ALGORITHM", "HS256")
    access_token_expire_minutes: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 30))
    
    # Configuración de base de datos
    postgres_server: str = os.getenv("POSTGRES_SERVER", "localhost")
    postgres_user: str = os.getenv("POSTGRES_USER", "user")  
    postgres_password: str = os.getenv("POSTGRES_PASSWORD", "password")
    postgres_db: str = os.getenv("POSTGRES_DB", "database")
    postgres_port: str = os.getenv("POSTGRES_PORT", "5432")
    database_url: str = f"postgresql+psycopg://{postgres_user}:{postgres_password}@{postgres_server}:{postgres_port}/{postgres_db}"

    # Database pool settings
    db_pool_size: int = int(os.getenv("DB_POOL_SIZE", "5")) # número de conexiones persistentes
    db_max_overflow: int = int(os.getenv("DB_MAX_OVERFLOW", "10")) # conexiones adicionales temporales
    db_pool_timeout: int = int(os.getenv("DB_POOL_TIMEOUT", "30")) # tiempo de espera para obtener una conexión
    db_pool_recycle: int = int(os.getenv("DB_POOL_RECYCLE", "3600")) # tiempo de reciclaje de conexiones

    # Configuración de cookies
    @property
    def cookie_secure(self) -> bool:
        """Cookies seguras solo en producción"""
        return self.environment == Environment.PRODUCTION
    
    @property
    def cookie_samesite(self) -> str:
        """SameSite policy basada en ambiente"""
        if self.environment == Environment.PRODUCTION:
            return "strict"
        return "lax"  # Más permisivo en desarrollo
    
    # Configuración de CORS
    @property
    def allowed_origins(self) -> List[str]:
        """Orígenes permitidos basados en ambiente"""
        if self.environment == Environment.PRODUCTION:
            return [
                "https://yourdomain.com",
                "https://www.yourdomain.com",
                "https://app.yourdomain.com"
            ]
        elif self.environment == Environment.STAGING:
            return [
                "https://staging.yourdomain.com",
                "http://localhost:3000",
                "http://127.0.0.1:3000"
            ]
        else:  # DEVELOPMENT
            return [
                "http://localhost:3000",    # React default
                "http://localhost:3001",    # React alternative
                "http://127.0.0.1:3000",    # Local IP
                # "http://localhost:8080",    # Vue.js default
                # "http://localhost:5173",    # Vite default
                # "http://localhost:4200"     # Angular default
            ]
    
    class Config:
        env_file = ".env"
        case_sensitive = False

class CookieConfig:
    """Configuración específica para cookies"""
    
    def __init__(self, settings: Settings):
        self.settings = settings
    
    @property
    def secure(self) -> bool:
        """Cookies seguras solo en HTTPS/producción"""
        return self.settings.cookie_secure
    
    @property
    def samesite(self) -> str:
        """Política SameSite"""
        return self.settings.cookie_samesite
    
    @property
    def httponly(self) -> bool:
        """Cookies httpOnly para tokens de autenticación"""
        return True
    
    @property
    def max_age_auth(self) -> int:
        """Tiempo de vida para cookies de autenticación"""
        return self.settings.access_token_expire_minutes * 60
    
    @property
    def max_age_session(self) -> int:
        """Tiempo de vida para cookies de sesión"""
        return 24 * 60 * 60  # 24 horas
    
    @property
    def max_age_preferences(self) -> int:
        """Tiempo de vida para preferencias de usuario"""
        return 365 * 24 * 60 * 60  # 1 año

# Instancia global de configuración
settings = Settings()
cookie_config = CookieConfig(settings)