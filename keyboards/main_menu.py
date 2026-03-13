from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def main_menu():

    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🔧 Services")],
            [KeyboardButton(text="📸 Our works")],
            [KeyboardButton(text="📅 Book appointment")],
            [KeyboardButton(text="👤 My account")]
        ],
        resize_keyboard=True
    )

    return keyboard