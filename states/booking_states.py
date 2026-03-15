from aiogram.fsm.state import StatesGroup, State


class BookingState(StatesGroup):

    user_id = State()
    service_id = State()
    date = State()
    time = State()
