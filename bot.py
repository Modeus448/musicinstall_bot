import asyncio
from aiogram import Bot, Dispatcher
from handiers import routter

async def main():
    bot = Bot(token ="8554867369:AAGdJPr2MSC4WS3PEf0QxWGtf_FOWv9OuiY")
    dp = Dispatcher()
    dp.include_router(routter)
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Bot stopped by user")

