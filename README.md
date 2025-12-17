# 3Dtoday Bot

📌 **Описание**  
Telegram-бот-консультант по 3D-печати, использующий базу знаний с сайта 3Dtoday.  

Бот использует два LLM-агента:
- Классификация запроса
- Генерация ответа с учетом контекста из FAISS индекса

Бот ведет интерактивный диалог с пользователем, задает уточняющие вопросы и дает рекомендации по параметрам печати, причинам проблем и ссылкам на статьи.

---

## 🛠 Установка

```bash
git clone <репозиторий>
cd 3dtoday_bot
pip install -r requirements.txt

📂 Подготовка данных

Сбор ссылок:

python src/collect_wiki.py


Извлечение контента:

python src/extract_content.py


Нарезка на чанки:

python src/chunk_content.py


Построение FAISS индекса:

python src/build_faiss.py

🚀 Запуск бота
python main.py

🔧 Архитектура

src/collect_wiki.py — сбор ссылок с Wiki 3Dtoday

src/extract_content.py — парсинг статей и назначение категорий

src/chunk_content.py — разбиение текста на чанки

src/build_faiss.py — генерация embeddings и FAISS индекса

src/bot_handlers.py — хэндлеры Telegram-бота

main.py — точка входа для запуска бота