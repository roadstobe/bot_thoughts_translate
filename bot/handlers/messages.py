from aiogram import Router
from aiogram.types import Message

from bot.services.claude import translate

router = Router()

@router.message()
async def message_handler(message: Message) -> None:
    if message.text is not None:
        translated = await translate(message.text)
        await message.answer(translated)
