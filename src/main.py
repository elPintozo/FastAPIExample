from typing import Dict
from fastapi import FastAPI, status
from datetime import datetime, timezone
from fastapi.middleware.cors import CORSMiddleware
from src.config.settings import settings
from src.api.v1.routers.movies import movie_router as v1_movies
from src.api.v1.routers.oauth2 import oauth_router as v1_oauth
from src.middleware.logging_middleware import LoggingMiddleware
from src.middleware.security_header_middleware import SecurityHeadersMiddleware
from src.middleware.cors_debug_middleware import CORSDebugMiddleware
from src.events.lifespan import lifespan


print('Settings loaded:', settings.model_dump())

# Initialize FastAPI app
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    debug=settings.debug,
    description="API with OAuth2, Movies and CORS support",
    lifespan=lifespan
)

# ✅ CORS MIDDLEWARE - DEBE IR ANTES que otros middlewares
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=True, 
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=[
        "Authorization",           # ✅ Para Bearer tokens
        "Content-Type",           # ✅ Para JSON
        "Accept",                 # ✅ Para content negotiation
        "Origin",                 # ✅ Para CORS
        # "X-Requested-With",       # ✅ Para AJAX
        # "X-Request-ID",           # ✅ Para tracing
        "Cache-Control",          # ✅ Para control de caché
        "Pragma"                  # ✅ Para HTTP/1.0
    ],
    expose_headers=[
        "X-Total-Count",          # ✅ Para paginación
        "X-Request-ID",           # ✅ Para debugging
        "X-Rate-Limit-Remaining", # ✅ Para rate limiting
        "Set-Cookie"              # ✅ Para cookies (si es necesario)
    ]
)

# Add logging middleware
app.add_middleware(LoggingMiddleware)

# Add CORS debug middleware (for testing purposes)
# app.add_middleware(CORSDebugMiddleware)

# Add security headers middleware
# app.add_middleware(SecurityHeadersMiddleware)

# Include API routers
app.include_router(v1_movies, prefix="/api/v1/movies")
app.include_router(v1_oauth, prefix="/api/v1/oauth")

@app.get("/", status_code=status.HTTP_200_OK, tags=["root"])
def read_root() -> Dict[str, str]:
    return {
        "message": f"Welcome to {settings.app_name}!",
        "version": settings.app_version,
        "environment": settings.environment.value,
        "docs_url": "/docs",
        "redoc_url": "/redoc"
    }

@app.get("/health", status_code=status.HTTP_200_OK, tags=["health"])
def health_check() -> Dict[str, str | bool | list[str]]:
    return {
        "status": "healthy",
        "environment": settings.environment.value,
        "cors_enabled": True,
        "allowed_origins": settings.allowed_origins
    }

@app.get("/version", status_code=status.HTTP_200_OK, tags=["version"])
def version() -> Dict[str, str]:
    return {
        "version": settings.app_version,
        "app_name": settings.app_name
    }

@app.get("/cors-test", status_code=status.HTTP_200_OK, tags=["testing"])
def cors_test() -> Dict[str, str | list[str]]:
    """Endpoint para probar que CORS funciona correctamente"""
    return {
        "message": "CORS is working!",
        "timestamp": datetime.now(timezone.utc).isoformat() + "Z",
        "allowed_origins": settings.allowed_origins
    }