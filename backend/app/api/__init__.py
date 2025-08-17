from fastapi import APIRouter
from .patients import router as patients_router
from .trials import router as trials_router
from .disease_data import router as disease_data_router

api_router = APIRouter()

api_router.include_router(patients_router, prefix="/patients", tags=["patients"])
api_router.include_router(trials_router, prefix="/trials", tags=["trials"])
api_router.include_router(disease_data_router, prefix="/disease-data", tags=["disease-data"])
