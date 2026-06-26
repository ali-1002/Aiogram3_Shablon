import asyncio
import logging
from loader import dp, bot
from handlers.users import setup_handlers
from middlewares.throttling import ThrottlingMiddleware

async def main() -> None:

    # Connect all routers
    main_router = setup_handlers()
    dp.include_router(main_router)

    # Antispam middleware
    dp.message.middleware(ThrottlingMiddleware(slow_mode_delay = 3))

    logging.info("Starting bot...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())