from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def profile_keyboard():

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="✏️ Edit profile",
                    callback_data="edit_profile"
                )
            ]
        ]
    )

    return keyboard

def edit_profile_menu():
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="Name",
                    callback_data="edit_profile_name"
                )
            ],
            [
                InlineKeyboardButton(
                    text="Phone number",
                    callback_data="edit_profile_phone"
                )
            ],
            [
                InlineKeyboardButton(
                    text="Car",
                    callback_data="edit_profile_car"
                )
            ],
            [
                InlineKeyboardButton(
                    text="Car plates",
                    callback_data="edit_profile_plate"
                )
            ]
        ]
    )
    return keyboard