from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.chat import router as chat_router

from core.database import Base, engine
# Import models so SQLAlchemy can detect them
from models.interaction import Interaction
from api.interaction import router as interaction_router

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI First CRM API",
    description="AI First CRM Backend for HCP Interaction Logging",
    version="1.0.0",
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(interaction_router)
app.include_router(chat_router)

@app.get("/")
async def root():
    return {
        "status": "success",
        "message": "AI First CRM Backend Running",
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy"
    }