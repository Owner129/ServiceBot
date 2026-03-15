from aiogram import Router, F
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery
from datetime import datetime
from database.queries import create_booking, get_services, get_booked_times, get_service
from keyboards.booking_kb import calendar_keyboard, time_keyboard, services_keyboard
from states.booking_states import BookingState
from utils.helpers import get_user_id

router = Router()

ALL_TIMES = [
    "09:00","10:00","11:00",
    "12:00","13:00","14:00",
    "15:00","16:00","17:00"
]


@router.callback_query(F.data == "book_appointment")
async def start_booking(callback: CallbackQuery):

    services = await get_services()

    await callback.message.answer(
        "<b>Select service</b>",
        parse_mode="HTML",
        reply_markup=services_keyboard(services)
    )


@router.callback_query(F.data.startswith("service_"))
async def select_service(callback: CallbackQuery, state: FSMContext):

    service_id = int(callback.data.split("_")[1])

    await state.update_data(service_id=service_id)

    await callback.message.edit_text(
        "<b>Select date</b>",
        parse_mode="HTML",
        reply_markup=calendar_keyboard()
    )

    await state.set_state(BookingState.date)


@router.callback_query(F.data.startswith("date_"), BookingState.date)
async def select_date(callback: CallbackQuery, state: FSMContext):

    date = callback.data.split("_")[1]

    data = await state.get_data()
    date_obj = datetime.strptime(date, "%Y-%m-%d").date()
    service_id = data["service_id"]

    service = await get_service(service_id)

    duration = service["duration"]

    booked = await get_booked_times(date_obj)

    blocked = set()

    slots_needed = duration // 60

    for booked_time in booked:

        hour = int(booked_time.split(":")[0])

        for i in range(slots_needed):
            blocked.add(f"{hour+i:02d}:00")

    keyboard = time_keyboard(ALL_TIMES, blocked)

    await state.update_data(date=date)

    await callback.message.edit_text(
        "<b>Select time</b>",
        parse_mode="HTML",
        reply_markup=keyboard
    )

    await state.set_state(BookingState.time)


@router.callback_query(F.data.startswith("time_"), BookingState.time)
async def select_time(callback: CallbackQuery, state: FSMContext):

    time_str = callback.data.split("_")[1]
    time = datetime.strptime(time_str, "%H:%M").time()

    data = await state.get_data()

    service_id = data["service_id"]
    date = datetime.strptime(data["date"], "%Y-%m-%d").date()

    user = await get_user_id(callback.from_user.id)

    await create_booking(
        user["id"],
        service_id,
        date,
        time
    )

    await callback.message.edit_text(
        f"""✅ <b>Booking confirmed</b>

📅 Date: {date}
⏰ Time: {time}
""",
        parse_mode="HTML"
    )

    await state.clear()