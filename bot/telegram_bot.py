import asyncio
from aiogram import Bot, Dispatcher, types
from config import BOT_TOKEN
from src.orchestrator.pipeline import answer_with_two_agents
from src.embeddings.build_faiss import build_faiss_index
from src.chunking.chunk_text import split_into_chunks
from src.embeddings.embedder import get_embedder
from src.ingestion.build_corpus import build_wiki_corpus
import json

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# Загружаем данные
with open("data/processed/3dtoday_chunks.json", "r", encoding="utf-8") as f:
    KB_CHUNKS = json.load(f)

embedder = get_embedder()
from faiss import read_index
index = read_index("data/indexes/3dtoday.index")

# Стартовое приветствие
@dp.message(commands=["start", "help"])
async def send_welcome(message: Message):
    await message.answer(
        "👋 Привет! Я бот-консультант по 3D-печати.\n"
        "Задайте свой вопрос, и я постараюсь помочь!"
    )

@dp.message()
async def handle_message(message: types.Message):
    await message.answer("⏳ Обрабатываю запрос...")
    answer = await answer_with_two_agents(message.text, KB_CHUNKS)
    await message.answer(answer)

async def main():
    await dp.start_polling(bot)

import nest_asyncio
nest_asyncio.apply()
asyncio.run(main())