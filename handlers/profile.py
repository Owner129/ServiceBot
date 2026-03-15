from aiogram import Router, F
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, CallbackQuery

from keyboards.booking_kb import cancel_booking_kb, confirm_cancel_kb
from keyboards.main_menu import main_menu
from keyboards.profile_kb import profile_keyboard, edit_profile_menu
from database.queries import get_user_by_messenger_id, update_user_name, update_user_phone, update_user_car, \
    update_user_car_plate, get_bookings, delete_booking
from states.user_states import EditProfile

router = Router()
@router.callback_query(F.data == "my_account")
async def my_account(callback: CallbackQuery):
    messenger_id = callback.from_user.id

    # Отримуємо користувача з бази даних
    user = await get_user_by_messenger_id(messenger_id)

    # Перевірка чи користувач існує
    if not user:
        await callback.message.answer("Profile not found")
        return

    # Формуємо текст для профілю
    text = f"""
👤 <b>My profile</b>

Name: {user['first_name']} {user['last_name']}
Phone: {user['phone']}
Car: {user['car_brand']} {user['car_model']}
Plates: {user['car_plate']}
"""

    # Відправляємо відповідь користувачу
    await callback.message.answer(
        text,
        parse_mode="HTML",
        reply_markup=profile_keyboard()
    )
@router.callback_query(F.data == "edit_profile")
async def edit_profile(callback: CallbackQuery):

    await callback.message.answer("What do you want to edit?",
                                  reply_markup=edit_profile_menu())

#EDIT NAME
@router.callback_query(F.data == "edit_profile_name")
async def edit_profile_name(callback: CallbackQuery, state: FSMContext):

    await callback.message.answer("Enter new full name")

    await state.set_state(EditProfile.full_name)
@router.message(EditProfile.full_name)
async def save_new_name(message: Message, state: FSMContext):

    full_name = message.text.strip()

    parts = full_name.split()
    first_name = parts[0]
    last_name = parts[1]
    messenger_id = message.from_user.id

    await update_user_name(messenger_id, first_name, last_name)
    await message.answer("Name updated ✅")

    await state.clear()

#EDIT PHONE
@router.callback_query(F.data == "edit_profile_phone")
async def edit_profile_phone(callback: CallbackQuery, state: FSMContext):

    await callback.message.answer("Enter new phone number")

    await state.set_state(EditProfile.phone_number)
@router.message(EditProfile.phone_number)
async def save_new_phone(message: Message, state: FSMContext):

    phone = message.text
    messenger_id = message.from_user.id

    await update_user_phone(messenger_id, phone)
    await message.answer(f"Phone number updated ✅")

    await state.clear()

#EDIT CAR
@router.callback_query(F.data == "edit_profile_car")
async def edit_profile_car(callback: CallbackQuery, state: FSMContext):

    await callback.message.answer("Enter new car (brand and model)")

    await state.set_state(EditProfile.car_info)
@router.message(EditProfile.car_info)
async def save_new_car(message: Message, state: FSMContext):

    car_info = message.text.strip()

    parts = car_info.split()
    car_brand = parts[0]
    car_model = parts[1]
    messenger_id = message.from_user.id

    await update_user_car(messenger_id, car_brand, car_model)
    await message.answer("Car updated ✅")

    await state.clear()

#EDIT PLATES
@router.callback_query(F.data == "edit_profile_plate")
async def edit_profile_plate(callback: CallbackQuery, state: FSMContext):

    await callback.message.answer("Enter new plate")

    await state.set_state(EditProfile.car_plate)
@router.message(EditProfile.car_plate)
async def save_new_car_plate(message: Message, state: FSMContext):
    car_plate = message.text
    messenger_id = message.from_user.id

    await update_user_car_plate(messenger_id, car_plate)
    await message.answer("Plates updated ✅")

    await state.clear()

@router.callback_query(F.data == "go_to_menu")
async def go_to_menu(callback: CallbackQuery):
    await callback.message.answer(f"<b>Main Menu</b>",
                                  parse_mode="HTML"
                                  ,reply_markup=main_menu())

@router.callback_query(F.data == "show_my_bookings")
async def show_my_bookings(callback: CallbackQuery):

    user = await get_user_by_messenger_id(callback.from_user.id)

    bookings = await get_bookings(user["id"])

    if not bookings:
        await callback.message.answer("No bookings found")
        return

    for booking in bookings:

        date = booking["date"].strftime("%d.%m.%Y")
        time = booking["time"].strftime("%H:%M")

        text = (
            f"🔧 Service: {booking['name']}\n"
            f"📅 Date: {date}\n"
            f"⏰ Time: {time}"
        )

        await callback.message.answer(
            text,
            reply_markup=cancel_booking_kb(user["id"])
        )

@router.callback_query(F.data.startswith("cancel_"))
async def ask_cancel_booking(callback: CallbackQuery):

    booking_id = int(callback.data.split("_")[1])

    await callback.message.edit_text(
        "⚠️ Are you sure you want to cancel this booking?",
        reply_markup=confirm_cancel_kb(booking_id)
    )

@router.callback_query(F.data.startswith("confirm_cancel_"))
async def confirm_cancel(callback: CallbackQuery):

    booking_id = int(callback.data.split("_")[2])

    await delete_booking(booking_id)

    await callback.message.edit_text(
        "❌ Booking cancelled"
    )
@router.callback_query(F.data == "back_bookings")
async def back_to_bookings(callback: CallbackQuery):

    await show_my_bookings(callback)