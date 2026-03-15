from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def list_keyboard():
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="📅 Book appointment",
                    callback_data="book_appointment"
                )
            ],
            [
                InlineKeyboardButton(
                    text="🛠️ Menu",
                    callback_data="go_to_menu"
                )
            ]
        ]
    )

    return keyboard