import asyncio
import logging
import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher
from config import config
from aiogram.filters import CommandStart
from aiogram.types import Message
import sys





logging.basicConfig(level=logging.INFO, stream=sys.stdout)
logger = logging.getLogger(__name__)
bot =Bot(token=config.BOT_TOKEN)
dp =Dispatcher()





@dp.message(CommandStart())
async def start_handler(message=Message):
    await message.reply(text=message.text)





async def main() -> None:
    logger.info("=" * 60)
    logger.info("🚀 Инициализация бота UnitedClandom...")
    logger.info("=" * 60)


    await dp.start_polling(bot)





if __name__ == "__main__":
    asyncio.run(main())