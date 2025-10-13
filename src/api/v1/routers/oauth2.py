import uuid
from datetime import datetime, timedelta, timezone
from time import time
from fastapi import APIRouter, Response
from fastapi.exceptions import HTTPException
from src.api.v1.dependencies import (
    FormDataQuery,
    OAuthServiceDependency,
    TokenServiceDependency,
    TokenHeader
)

oauth_router = APIRouter()

@oauth_router.post("/token", tags=["oauth2"])
def login(response: Response,
          form_data: FormDataQuery,
          oauth_service: OAuthServiceDependency,
          token_service: TokenServiceDependency):
    oauth = oauth_service.authenticate_user(form_data.username, form_data.password)
    if not oauth:
        raise HTTPException(status_code=401, detail="Incorrect username or password")
    if not oauth_service.is_user_active(oauth):
        raise HTTPException(status_code=403, detail="Inactive user")
    token = token_service.encode_token(oauth)

    # COOKIES SEGURAS - Alternativa moderna a localStorage
    # response.set_cookie(
    #     key="access_token",
    #     value=token.access_token,
    #     max_age=30*60,  # 30 minutos
    #     httponly=True,   # Anti-XSS: No accesible desde JavaScript
    #     secure=True,     # Solo HTTPS en producción
    #     samesite="strict"  # Anti-CSRF: Solo same-site requests
    # )
    
    # # Cookie de sesión (para UI)
    # response.set_cookie(
    #     key="user_session",
    #     value=f"{oauth.username}:{oauth.role}",
    #     max_age=30*60,
    #     httponly=False,  # Accesible para JavaScript (para UI)
    #     secure=True,
    #     samesite="strict"
    # )

    # Seguridad
    # response.headers["X-Content-Type-Options"] = "nosniff"        # Anti-MIME sniffing
    # response.headers["X-Frame-Options"] = "DENY"                  # Anti-clickjacking
    # response.headers["Cache-Control"] = "no-store, no-cache"      # No cachear tokens
    response.headers["Pragma"] = "no-cache"                       # HTTP/1.0 compatibility

    # # Informativos
    # response.headers["X-Token-Type"] = "Bearer"
    # response.headers["X-Token-Expires-In"] = "1800"               # 30 minutos
    # response.headers["X-Request-ID"] = str(uuid.uuid4())

    # # Rate limiting 
    # response.headers["X-Rate-Limit-Limit"] = "10"                # 10 logins por minuto
    # response.headers["X-Rate-Limit-Remaining"] = "9"                # Restantes
    # response.headers["X-Rate-Limit-Reset"] = str(int(time()) + 60)  # Reinicio en 60 segundos

    return token

@oauth_router.post("/users/profile", tags=["oauth2"])
def get_users(response: Response,
              token: TokenHeader,
              oauth_service: OAuthServiceDependency,
              token_service: TokenServiceDependency):
    decode_token = token_service.decode_token(token)
    if not decode_token:
        raise HTTPException(status_code=401, detail="Invalid token")
    validate_user = oauth_service.validate_user_from_token(decode_token.model_dump())
    if not validate_user:
        raise HTTPException(status_code=401, detail="Invalid user")
    
    # Limpiar TODAS las cookies de autenticación
    # response.set_cookie(
    #     key="access_token",
    #     value="",
    #     expires=datetime.now(timezone.utc) - timedelta(days=1),  # ✅ Expirar en el pasado
    #     httponly=True,
    #     secure=True,
    #     samesite="strict"
    # )
    
    # response.set_cookie(
    #     key="user_session",
    #     value="",
    #     expires=datetime.now(timezone.utc) - timedelta(days=1),
    #     httponly=False,
    #     secure=True,
    #     samesite="strict"
    # )

    # Seguridad y optimización de headers
    # response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "SAMEORIGIN"            # Permitir mismo origen
    response.headers["Cache-Control"] = "private, max-age=300"    # Cache privado 5 min
    
    # # Debug y trazabilidad
    # response.headers["X-Request-ID"] = str(uuid.uuid4())
    # response.headers["X-User-Role"] = validate_user.role
    
    # # Cacheo condicional con ETag
    # user_etag = f'"{validate_user.username}-{validate_user.role}"'
    # response.headers["ETag"] = user_etag

    return oauth_service.get_users_by_username(validate_user.username)

@oauth_router.get("/users/", tags=["oauth2"])
def get_users_list(token: TokenHeader,
                   oauth_service: OAuthServiceDependency,
                   token_service: TokenServiceDependency):
    decode_token = token_service.decode_token(token)
    if not decode_token:
        raise HTTPException(status_code=401, detail="Invalid token")
    validate_user = oauth_service.validate_user_from_token(decode_token.model_dump())
    if not validate_user:
        raise HTTPException(status_code=401, detail="Invalid user")
    return oauth_service.get_users(validate_user.role)