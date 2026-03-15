from datetime import datetime, timedelta
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def services_keyboard(services):

    keyboard = []

    for service in services:

        keyboard.append([
            InlineKeyboardButton(
                text=f"{service['name']} - £{service['price']}",
                callback_data=f"service_{service['service_id']}"
            )
        ])

    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def calendar_keyboard():

    today = datetime.today()

    keyboard = []

    keyboard.append([
        InlineKeyboardButton(text="Mon", callback_data="ignore"),
        InlineKeyboardButton(text="Tue", callback_data="ignore"),
        InlineKeyboardButton(text="Wed", callback_data="ignore"),
        InlineKeyboardButton(text="Thu", callback_data="ignore"),
        InlineKeyboardButton(text="Fri", callback_data="ignore"),
        InlineKeyboardButton(text="Sat", callback_data="ignore"),
        InlineKeyboardButton(text="Sun", callback_data="ignore"),
    ])

    row = []

    for i in range(30):

        day = today + timedelta(days=i)

        row.append(
            InlineKeyboardButton(
                text=day.strftime("%d %b"),
                callback_data=f"date_{day.strftime('%Y-%m-%d')}"
            )
        )

        if len(row) == 7:
            keyboard.append(row)
            row = []

    if row:
        keyboard.append(row)

    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def time_keyboard(times, booked):

    keyboard = []
    row = []

    for time in times:

        if time in booked:
            text = f"❌ {time}"
            data = "ignore"
        else:
            text = time
            data = f"time_{time}"

        row.append(
            InlineKeyboardButton(text=text, callback_data=data)
        )

        if len(row) == 3:
            keyboard.append(row)
            row = []

    if row:
        keyboard.append(row)

    return InlineKeyboardMarkup(inline_keyboard=keyboard)

def cancel_booking_kb(booking_id):

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="❌ Cancel booking",
                    callback_data=f"cancel_{booking_id}"
                )
            ]
        ]
    )

    return keyboard


def confirm_cancel_kb(booking_id):

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="✅ Yes, cancel",
                    callback_data=f"confirm_cancel_{booking_id}"
                )
            ],
            [
                InlineKeyboardButton(
                    text="⬅ Back",
                    callback_data="back_bookings"
                )
            ]
        ]
    )

    return keyboard