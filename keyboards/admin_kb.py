from aiogram.types import ReplyKeyboardMarkup, InlineKeyboardMarkup, InlineKeyboardButton, KeyboardButton


def admin_menu():

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="➕ Add service", callback_data="add_service")],
            [InlineKeyboardButton(text="✏️ Edit service", callback_data="edit_service")],
            [InlineKeyboardButton(text="❌ Delete service", callback_data="delete_service")],
            [InlineKeyboardButton(text="📋 Services list", callback_data="list_services")],
            [InlineKeyboardButton(text="🗓️ Booking list", callback_data="list_bookings")],
        ],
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
