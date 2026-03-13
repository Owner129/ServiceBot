from aiogram import Router
from aiogram.types import Message

router = Router()

@router.message(lambda m: m.text == "📸 Our works")
async def portfolio(message: Message):

    await message.answer_photo(
        photo="PHOTO_FILE_ID",
        caption="Brake replacement"
    )