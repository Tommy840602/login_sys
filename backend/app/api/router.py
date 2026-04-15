from fastapi import APIRouter
from app.api.v1.auth import router as auth_router
from app.api.v1.oauth import router as oauth_router
from app.api.v1.posts import router as posts_router
from app.api.v1.messages import router as messages_router
from app.api.v1.admin import router as admin_router

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(auth_router)
api_router.include_router(oauth_router)
api_router.include_router(posts_router)
api_router.include_router(messages_router)
api_router.include_router(admin_router)