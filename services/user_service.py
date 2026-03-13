from database.queries import create_user


async def register_user(user):

    await create_user(
        user.id,
        user.messenger_id,
        user.first_name,
        user.last_name,
        user.phone_number
    )