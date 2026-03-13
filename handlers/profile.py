from aiogram import Router, F
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, CallbackQuery
from keyboards.profile_kb import profile_keyboard, edit_profile_menu
from database.queries import get_user_by_messenger_id, update_user_name, update_user_phone, update_user_car, \
    update_user_car_plate
from states.user_states import EditProfile

router = Router()
@router.message(lambda m: m.text == "👤 My account")
async def my_account(message: Message):

    messenger_id = message.from_user.id

    user = await get_user_by_messenger_id(messenger_id)

    if not user:
        await message.answer("Profile not found")
        return

    text = f"""
👤 <b>My profile</b>

Name: {user['first_name']} {user['last_name']}
Phone: {user['phone']}
Car: {user['car_brand']} {user['car_model']}
Plates: {user['car_plate']}
"""

    await message.answer(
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
