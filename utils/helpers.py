from database.queries import get_user_by_messenger_id


async def get_user_id(messenger_id: int):
    user_id = await get_user_by_messenger_id(messenger_id)
    return user_id