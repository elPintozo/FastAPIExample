import time
import logging
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware

logger = logging.getLogger(__name__)

class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start_time = time.time()
        
        # Log request
        logger.info(f"🔍 {request.method} {request.url.path} - Client: {request.client}")
        # print(f"🔍 {request.method} {request.url.path} - Client: {request.client}")
        # Process request
        response = await call_next(request)
        
        # Calculate processing time
        process_time = time.time() - start_time
        
        # Log response
        logger.info(
            f"✅ {request.method} {request.url.path} - "
            f"Status: {response.status_code} - "
            f"Time: {process_time:.3f}s"
        )
        # print(
        #     f"✅ {request.method} {request.url.path} - "
        #     f"Status: {response.status_code} - "
        #     f"Time: {process_time:.3f}s"
        # )
        # Add custom header
        response.headers["X-Process-Time"] = f"{process_time:.3f}s"
        
        return response