from aiogram import types, F
from aiogram.filters.command import Command
from database import get_quiz_index, update_quiz_index, get_user_stats
from keyboards import generate_options_keyboard, get_start_keyboard
from quiz_data import quiz_data

async def get_question(message, user_id):

    # Получение текущего вопроса из словаря состояний пользователя
    current_question_index = await get_quiz_index(user_id)
    question_data = quiz_data[current_question_index]   #['correct_option']
    #opts = quiz_data[current_question_index]['options']
    kb = generate_options_keyboard(question_data['options'],
                                   question_data['options'][question_data['correct_option']],
                                   question_data['correct_option']
    )

    await message.answer(f"{question_data['question']}", reply_markup=kb)

async def new_quiz(message):
    user_id = message.from_user.id
    current_question_index = 0
    await update_quiz_index(user_id, current_question_index)
    await get_question(message, user_id)

async def cmd_start(message: types.Message):
    await message.answer("Добро пожаловать в квиз!", reply_markup=get_start_keyboard())

async def cmd_quiz(message: types.Message):
    await message.answer("Давайте начнем квиз!")
    await new_quiz(message)

async def cmd_stats(message: types.Message):
    stats = await get_user_stats(message.from_user.id)
    if stats:
        correct, total, last_played = stats
        await message.answer(
            f"Ваша статистика:\n"
            f"Правильных ответов: {correct}/{total}\n"
            f"Последняя игра: {last_played}"
        )
    else:
        await message.answer("У вас еще нет статистики. Начните квиз!")

async def handle_answer(callback: types.CallbackQuery):
    parts = callback.data.split("_")

    if len(parts) != 3:
        await callback.answer("Ошибка данных", show_alert=True)
        return
    
    chosen_option_index = int(parts[1])
    is_correct = (parts[2] == "right")

    await callback.bot.edit_message_reply_markup(
        chat_id=callback.from_user.id,
        message_id=callback.message.message_id,
        reply_markup=None
    )

    current_question_index = await get_quiz_index(callback.from_user.id)
    question_data = quiz_data[current_question_index]

    chosen_text = question_data['options'][chosen_option_index]

    if is_correct:
        await callback.message.answer(f"Вы выбрали: {chosen_text}\nВерно!")
    else:
        correct_text = question_data['options'][question_data['correct_option']]
        await callback.message.answer(f"Вы выбрали {chosen_text}\n"
                                      f"Неправильно. Правильный ответ:{correct_text}")
    current_question_index += 1
    await update_quiz_index(callback.from_user.id, current_question_index, is_correct)

    if current_question_index < len(quiz_data):
        await get_question(callback.message, callback.from_user.id)
    else:
        await callback.message.answer("Это был последний вопрос! Квиз завершен.")