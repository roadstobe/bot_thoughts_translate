from aiogram import Router
from aiogram.types import Message

router = Router()

@router.message()
async def message_handler(message: Message) -> None:
    await message.answer(f"Echo: {message.text}")