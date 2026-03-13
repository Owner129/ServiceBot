from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def time_keyboard():

    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="10:00", callback_data="time_10")],
            [InlineKeyboardButton(text="12:00", callback_data="time_12")],
            [InlineKeyboardButton(text="14:00", callback_data="time_14")]
        ]
    )