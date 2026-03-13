from aiogram import Router
from aiogram.types import Message
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext

from config import ServiceName
from database.queries import create_user, get_user_by_messenger_id
from keyboards.main_menu import main_menu
from states.user_states import SingUp
from keyboards.user_kb import phone_keyboard


router = Router()


@router.message(CommandStart())
async def start(message: Message, state: FSMContext):
    await state.clear()
    messenger_id = message.from_user.id
    user = await get_user_by_messenger_id(messenger_id)
    if user:
        await message.answer(
            f"Welcome back {user['first_name']} 🚗",
            reply_markup = main_menu()
        )
        return
    await state.update_data(messenger_id=messenger_id)

    await message.answer(
        f"Welcome to {ServiceName}!\n\nPlease share your phone number",
        reply_markup=phone_keyboard()
    )

    await state.set_state(SingUp.phone_number)
@router.message(SingUp.phone_number)
async def get_phone(message: Message, state: FSMContext):

    if not message.contact:
        await message.answer("Please use SHARE PHONE button")
        return

    await state.update_data(phone=message.contact.phone_number)

    await message.answer("Enter your name")

    await state.set_state(SingUp.first_name)
@router.message(SingUp.first_name)
async def get_name(message: Message, state: FSMContext):

    await state.update_data(first_name=message.text)

    await message.answer("Enter your surname")

    await state.set_state(SingUp.last_name)
@router.message(SingUp.last_name)
async def get_surname(message: Message, state: FSMContext):

    await state.update_data(last_name=message.text)

    await message.answer("Enter your car brand")

    await state.set_state(SingUp.car_brand)
@router.message(SingUp.car_brand)
async def get_car_brand(message: Message, state: FSMContext):

    await state.update_data(car_brand=message.text)

    await message.answer("Enter your car model")

    await state.set_state(SingUp.car_model)
@router.message(SingUp.car_model)
async def get_car_model(message: Message, state: FSMContext):

    await state.update_data(car_model=message.text)
    await message.answer("Enter your car number")
    await state.set_state(SingUp.car_plate)
@router.message(SingUp.car_plate)
async def get_car_number(message: Message, state: FSMContext):

    data = await state.get_data()

    telegram_id = message.from_user.id
    phone = data["phone"]
    first_name = data["first_name"]
    last_name = data["last_name"]
    car_brand = data["car_brand"]
    car_model = data["car_model"]
    car_plate = message.text

    await create_user(
        telegram_id,
        phone,
        first_name,
        last_name,
        car_brand,
        car_model,
        car_plate
    )

    await message.answer("Registration completed ✅")

    await state.clear()