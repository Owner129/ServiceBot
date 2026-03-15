from aiogram import Router, F
from aiogram.types import CallbackQuery
from database.queries import get_services
from keyboards.services_kb import list_keyboard

router = Router()
@router.callback_query(F.data == "services")
async def services(callback: CallbackQuery):
    services = await get_services()

    text = "Our services list:\n\n"

    for service in services:
        text += f"- {service['name']} - £{service['price']}\n"

    await callback.message.answer(text, reply_markup=list_keyboard())
