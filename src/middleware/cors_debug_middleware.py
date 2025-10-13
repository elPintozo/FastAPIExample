from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request

class CORSDebugMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        # Log CORS info
        origin = request.headers.get("origin")
        method = request.method
        
        print(f"🌐 CORS Request: {method} from origin: {origin}")
        
        response = await call_next(request)
        
        # Log CORS headers in response
        cors_headers = {k: v for k, v in response.headers.items() 
                       if k.lower().startswith('access-control')}
        print(f"📤 CORS Response headers: {cors_headers}")
        
        return response