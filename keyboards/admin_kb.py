from aiogram.types import ReplyKeyboardMarkup, InlineKeyboardMarkup, InlineKeyboardButton, KeyboardButton
from aiogram.utils import keyboard


def admin_menu():

    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="➕ Add service")],
            [KeyboardButton(text="✏️ Edit service")],
            [KeyboardButton(text="❌ Delete service")],
            [KeyboardButton(text="📋 Services list")]
        ],
        resize_keyboard=True
    )

    return keyboard

def edit_service_menu():
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Name", callback_data="edit_name")],
            [InlineKeyboardButton(text="Description", callback_data="edit_description")],
            [InlineKeyboardButton(text="Price", callback_data="edit_price")],
            [InlineKeyboardButton(text="Duration", callback_data="edit_duration")],
        ]
    )
    return keyboard
