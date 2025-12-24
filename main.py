import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.filters.command import Command
from aiogram import F

from config import API_TOKEN
import database
import handlers

logging.basicConfig(level=logging.INFO)

async def main():
    bot = Bot(token=API_TOKEN)
    dp = Dispatcher()
    # Регистрация обработчиков
    dp.message.register(handlers.cmd_start, Command("start"))
    dp.message.register(handlers.cmd_quiz, Command("quiz"))
    dp.message.register(handlers.cmd_quiz, F.text == "Начать игру")
    dp.message.register(handlers.cmd_stats, Command("stats"))
    
    dp.callback_query.register(handlers.handle_answer, F.data.startswith("answer_"))

    # Создание таблиц БД
    await database.create_table()

    # Запуск бота
    print("Бот запущен...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())   