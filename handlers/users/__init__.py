from aiogram import Router
from .start import start_router
from .echo import echo_router

def setup_handlers() -> Router:
    main_router = Router()
    main_router.include_routers(start_router)
    main_router.include_router(echo_router)

    return main_router