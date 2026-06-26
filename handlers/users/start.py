from aiogram import Router, types
from aiogram.filters import Command

start_router = Router()

# handlers for the start command
@start_router.message(Command("start"))
async def start_handler(message: types.Message):
    await message.answer("Hello Welcome to bot")