from aiogram import Router
from aiogram.types import Message
from database.queries import get_services

router = Router()
@router.message(lambda m: m.text == "🔧 Services")
async def services(message: Message):
    services = await get_services()

    text = "Our services list:\n\n"
    for service in services:
        text += f"- {service['name']} - £{service['price']}\n"
    await message.answer(text)