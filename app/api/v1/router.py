from fastapi import APIRouter
from app.api.v1.endpoints import admin_rules,stats

api_router=APIRouter(prefix="/api/v1")
api_router.include_router(admin_rules.router)
api_router.include_router(stats.router)