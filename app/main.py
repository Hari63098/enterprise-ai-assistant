from app.db.session.database_connection import get_db
from app.db.models.models import *
from app.api.routes.chat_routes import router
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from app.core.logging.logger import LoggingMiddleware
from app.core.config.langsmith_config import *

db = next(get_db())
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # change in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/api/v1/chat", tags=["Chat"])
app.add_middleware(LoggingMiddleware)


if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )