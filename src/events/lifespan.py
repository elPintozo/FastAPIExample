from contextlib import asynccontextmanager
from fastapi import FastAPI
import logging
from src.api.v1.services.database_sqlalchemy import get_sqlalchemy_database_service
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manejo del ciclo de vida de la aplicación"""
    
    # ✅ STARTUP - Configuración inicial
    logger.info("🚀 Starting up FastAPI application...")
    
    try:
        # Crear tablas de base de datos
        get_sqlalchemy_database_service().create_tables()
        
        # Verificar conexión
        if get_sqlalchemy_database_service().health_check():
            logger.info("✅ Database connection successful")
            print("Database is up and running!")
        else:
            logger.error("❌ Database connection failed")
            
        # Otras inicializaciones aquí...
        logger.info("✅ Application startup completed")
        
    except Exception as e:
        logger.error(f"❌ Startup error: {e}")
        raise
    
    # ✅ Yield control to FastAPI
    yield
    
    # ✅ SHUTDOWN - Limpieza
    logger.info("🔄 Shutting down FastAPI application...")
    
    try:
        # Cerrar conexiones, limpiar recursos, etc.
        logger.info("✅ Application shutdown completed")
    except Exception as e:
        logger.error(f"❌ Shutdown error: {e}")