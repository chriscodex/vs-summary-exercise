from fastapi import FastAPI
from datetime import datetime

from backend.middleware.logging_middleware import LoggingMiddleware

app = FastAPI()

# Registrar el middleware
app.add_middleware(LoggingMiddleware)

@app.post("/summaries")
def get_summary(payload: dict):
    text = payload.get("text", "")
    
    words = text.split()
    summary = " ".join(words[:10])

    return {
        "summary": summary,
        "timestamp": datetime.utcnow().isoformat()
    }
