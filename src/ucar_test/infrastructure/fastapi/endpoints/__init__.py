from fastapi import APIRouter

from .v1.incidents import incidents_router

api_v1_router = APIRouter(prefix="/api/v1")
api_v1_router.include_router(incidents_router)
