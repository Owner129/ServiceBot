from database.queries import get_services


async def list_services():

    return await get_services()