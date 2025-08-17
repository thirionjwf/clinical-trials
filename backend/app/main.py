from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .core.database import engine, Base
from .api import api_router

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Clinical Trials Matching API",
    description="API for clinical trials patient-trial matching system",
    version="1.0.0"
)

# CORS middleware for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(api_router, prefix="/api/v1")

@app.get("/")
async def root():
    return {"message": "Clinical Trials Matching API", "version": "1.0.0"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
