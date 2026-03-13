from aiogram.fsm.state import StatesGroup, State

class SingUp(StatesGroup):
    phone_number = State()
    first_name = State()
    last_name = State()
    car_brand = State()
    car_model = State()
    car_plate = State()

class EditProfile(StatesGroup):
    phone_number = State()
    first_name = State()
    last_name = State()
    full_name = State()
    car_brand = State()
    car_model = State()
    car_plate = State()
    car_info = State()