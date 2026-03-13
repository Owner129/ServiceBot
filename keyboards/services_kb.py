from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def services_keyboard(services):

    buttons = []

    for service in services:
        buttons.append(
            [InlineKeyboardButton(
                text=service["name"],
                callback_data=f"service_{service['id']}"
            )]
        )

    return InlineKeyboardMarkup(inline_keyboard=buttons)