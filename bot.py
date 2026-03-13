from aiogram import Bot, Dispatcher
import asyncio

from config import settings
from handlers import start, services, profile,booking, portfolio, admin

bot = Bot(token=settings.BOT_TOKEN)
dp = Dispatcher()

dp.include_router(start.router)
dp.include_router(services.router)
dp.include_router(booking.router)
dp.include_router(portfolio.router)
dp.include_router(admin.router)
dp.include_router(profile.router)
async def main():
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())
