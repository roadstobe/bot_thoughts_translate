from aiogram import Router

from .start import router as start_router
from .messages import router as messages_router

all_routers: list[Router] = [
    start_router,
    messages_router
]