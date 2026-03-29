# app/api/routes.py
from fastapi import APIRouter
from app.controller.openai_controller import router as ai_router

router = APIRouter()
router.include_router(ai_router, prefix="/openai")