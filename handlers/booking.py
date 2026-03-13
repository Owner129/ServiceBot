from aiogram import Router
from aiogram.filters import state
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from states.booking_states import BookingState

router = Router()

@router.message(lambda m: m.text == "Book appointment")
async def start_booking(message: Message):
    await state.set_state(BookingState.service)

    await message.answer("Select service")