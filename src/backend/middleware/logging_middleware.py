import time
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request

class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start_time = time.time()

        response = await call_next(request)

        process_time = (time.time() - start_time) * 1000  # ms

        # Aquí imprimimos el log. Puedes cambiar a logging si quieres.
        print(
            f"[LOG] Path: {request.url.path} | "
            f"Status: {response.status_code} | "
            f"Time: {process_time:.2f} ms"
        )

        return response
