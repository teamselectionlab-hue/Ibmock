"""
Main entry point.
Runs Aiogram bot (polling) + FastAPI admin panel (uvicorn) concurrently.
"""
import asyncio
import logging
import uvicorn

from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage

from config import BOT_TOKEN
from db.queries import init_db
from bot.handlers import registration, answers, admin
from bot.middlewares.rate_limit import RateLimitMiddleware
from services.scheduler import init_scheduler
from admin.panel import app as admin_app

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)
logger = logging.getLogger(__name__)

# Exposed so admin panel can trigger PDF sends
bot_instance: Bot = None


async def start_bot():
    global bot_instance
    if not BOT_TOKEN:
        raise ValueError("BOT_TOKEN not set in .env")

    bot = Bot(token=BOT_TOKEN)
    bot_instance = bot
    dp  = Dispatcher(storage=MemoryStorage())

    dp.message.middleware(RateLimitMiddleware())

    dp.include_router(registration.router)
    dp.include_router(answers.router)
    dp.include_router(admin.router)

    init_scheduler(bot)
    logger.info("Bot started. Polling...")
    await dp.start_polling(bot, allowed_updates=["message", "callback_query"])


async def start_admin():
    config = uvicorn.Config(
        admin_app,
        host="0.0.0.0",
        port=8080,
        log_level="warning"
    )
    server = uvicorn.Server(config)
    logger.info("Admin panel running on http://0.0.0.0:8080")
    await server.serve()


async def main():
    await init_db()
    logger.info("Database initialized.")
    await asyncio.gather(
        start_bot(),
        start_admin(),
    )


if __name__ == "__main__":
    asyncio.run(main())
