from fastapi import APIRouter

from app.api import parser

router = APIRouter()
router.include_router(parser.router, prefix="")
