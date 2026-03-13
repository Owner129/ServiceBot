from aiogram.fsm.state import State, StatesGroup


class AddService(StatesGroup):

    name = State()
    description = State()
    price = State()
    duration = State()

class EditService(StatesGroup):

    service_id = State()
    name = State()
    description = State()
    price = State()
    duration = State()

class DeleteService(StatesGroup):

    service_id = State()