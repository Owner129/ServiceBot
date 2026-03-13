from database.queries import create_booking_db


async def book_service(user_id, service_id, date, time):

    await create_booking_db(
        user_id,
        service_id,
        date,
        time
    )