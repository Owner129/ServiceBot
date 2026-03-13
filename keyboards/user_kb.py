from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def phone_keyboard():

    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(
                text="Share phone 📱",
                request_contact=True
            )]
        ],
        resize_keyboard=True,
        one_time_keyboard=True
    )

    return keyboard