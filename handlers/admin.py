from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from config import settings
from states.admin_states import AddService, EditService, DeleteService
from keyboards.admin_kb import admin_menu, edit_service_menu
from database.queries import add_service, get_services, update_service_name, update_service_description, \
    update_service_price, update_service_duration, delete_service_db, get_all_bookings

router = Router()


def is_admin(user_id):
    return user_id == settings.ADMIN_ID


# ADMIN PANEL
@router.message(Command("admin"))
async def admin_panel(message: Message):

    if not is_admin(message.from_user.id):
        return

    await message.answer(
        "Admin panel",
        reply_markup=admin_menu()
    )


#ADD SERVICE
@router.callback_query(F.data == "add_service")
async def add_service_start(callback: CallbackQuery, state: FSMContext):

    if not is_admin(callback.from_user.id):
        return

    await state.set_state(AddService.name)

    await callback.message.answer("Enter service name")
@router.message(AddService.name)
async def add_service_name(message: Message, state: FSMContext):

    await state.update_data(name=message.text)

    await state.set_state(AddService.description)

    await message.answer("Enter description")
@router.message(AddService.description)
async def add_service_description(message: Message, state: FSMContext):

    await state.update_data(description=message.text)

    await state.set_state(AddService.price)

    await message.answer("Enter price")
@router.message(AddService.price)
async def add_service_price(message: Message, state: FSMContext):

    await state.update_data(price=float(message.text))

    await state.set_state(AddService.duration)

    await message.answer("Enter duration (minutes)")
@router.message(AddService.duration)
async def add_service_duration(message: Message, state: FSMContext):

    data = await state.get_data()

    name = data["name"]
    description = data["description"]
    price = data["price"]
    duration = int(message.text)

    await add_service(name, description, price, duration)

    await message.answer("Service added ✅")

    await state.clear()


@router.callback_query(F.data == "list_services")
async def services_list(callback: CallbackQuery):

    if not is_admin(callback.from_user.id):
        return

    services = await get_services()

    text = ""

    for service in services:
        text += f"{service['service_id']} - {service['name']} (£{service['price']})\n"

    await callback.message.answer(text)


#EDIT SERVICE
@router.callback_query(F.data == "edit_service")
async def edit_service(callback: CallbackQuery, state: FSMContext):

    if not is_admin(callback.from_user.id):
        return

    services = await get_services()

    text = "Select service to edit:\n\n"

    for service in services:
        text += f"{service['service_id']} - {service['name']} (£{service['price']})\n"

    await callback.message.answer(text)
    await state.set_state(EditService.service_id)
@router.message(EditService.service_id)
async def select_service(message: Message, state: FSMContext):

    service_id = int(message.text)

    await state.update_data(service_id=service_id)

    await message.answer(
        "What do you want to edit?\n\n",
        reply_markup=edit_service_menu()
    )
@router.callback_query(F.data == "edit_name")
async def edit_name(callback: CallbackQuery, state: FSMContext):

    await callback.message.answer("Enter new name")

    await state.set_state(EditService.name)
@router.callback_query(F.data == "edit_description")
async def edit_description(callback: CallbackQuery, state: FSMContext):

    await callback.message.answer("Enter new description")

    await state.set_state(EditService.description)
@router.callback_query(F.data == "edit_price")
async def edit_price(callback: CallbackQuery, state: FSMContext):

    await callback.message.answer("Enter new price")

    await state.set_state(EditService.price)
@router.message(EditService.name)
async def process_new_name(message: Message, state: FSMContext):

    data = await state.get_data()

    service_id = data["service_id"]

    await update_service_name(service_id, message.text)

    await message.answer("Name updated ✅")

    await state.clear()
@router.message(EditService.description)
async def process_new_description(message: Message, state: FSMContext):

    data = await state.get_data()

    service_id = data["service_id"]

    await update_service_description(service_id, message.text)

    await message.answer("Description updated ✅")

    await state.clear()
@router.message(EditService.price)
async def process_new_price(message: Message, state: FSMContext):

    data = await state.get_data()

    service_id = data["service_id"]

    await update_service_price(service_id, int(message.text))

    await message.answer("Price updated ✅")

    await state.clear()
@router.message(EditService.duration)
async def edit_duration(callback: CallbackQuery, state: FSMContext):

    await callback.message.answer("Enter new duration (minutes)")

    await state.set_state(EditService.duration)
@router.message(EditService.duration)
async def process_new_price(message: Message, state: FSMContext):

    data = await state.get_data()

    service_id = data["service_id"]

    await update_service_duration(service_id, int(message.text))

    await message.answer("Price updated ✅")

    await state.clear()


#Delete Service
@router.callback_query(F.data == "delete_service")
async def delete_service(callback: CallbackQuery, state: FSMContext):

    if not is_admin(callback.from_user.id):
        return

    services = await get_services()

    text = "Select service to delete:\n\n"

    for service in services:
        text += f"{service['service_id']} - {service['name']} (£{service['price']})\n"

    await callback.message.answer(text)
    await state.set_state(DeleteService.service_id)
@router.message(DeleteService.service_id)
async def deleted_service(message: Message, state: FSMContext):
    service_id = int(message.text)
    await state.update_data(service_id=service_id)
    await delete_service_db(service_id)

    await message.answer("Service deleted ✅")

    await state.clear()

@router.callback_query(F.data == "list_bookings")
async def list_services(callback: CallbackQuery):
    if not is_admin(callback.from_user.id):
        return

    bookings = await get_all_bookings()

    for booking in bookings:
        text = (
            f"👤 Client: {booking['first_name']} {booking['last_name']}\n"
            f"📞 Phone: {booking['phone']}\n"
            f"🚗 Car: {booking['car_brand']} {booking['car_model']}\n"
            f"🔧 Service: {booking['name']}\n"
            f"📅 Date: {booking['date'].strftime('%d.%m.%Y')}\n"
            f"⏰ Time: {booking['time'].strftime('%H:%M')}"
        )

        await callback.message.answer(text)
