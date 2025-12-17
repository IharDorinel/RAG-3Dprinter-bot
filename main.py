import nest_asyncio
from src.bot_handlers import run_bot
import asyncio

nest_asyncio.apply()

if __name__ == "__main__":
    print("🚀 Запуск Telegram-бота 3Dtoday...")
    asyncio.run(run_bot())