from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def main_menu():

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🔧 Services",
                    callback_data="services"
                )
            ],
            [
                InlineKeyboardButton(
                    text="📸 Our works",
                    callback_data="our_works"
                )
            ],
            [
                InlineKeyboardButton(
                    text="📅 Book appointment",
                    callback_data="book_appointment"
                )
            ],
            [
                InlineKeyboardButton(
                    text="👤 My account",
                    callback_data="my_account"
                )
            ]
        ]
    )

    return keyboard