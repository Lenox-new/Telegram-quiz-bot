import aiosqlite
from config import DB_NAME

async def create_table():
    # Создаем соединение с базой данных (если она не существует, она будет создана)
    async with aiosqlite.connect(DB_NAME) as db:
        # Создаем таблицу
        await db.execute('''CREATE TABLE IF NOT EXISTS quiz_state 
                         (user_id INTEGER PRIMARY KEY, 
                         question_index INTEGER,
                         correct_answers INTEGER DEFAULT 0,
                         total_questions INTEGER DEFAULT 0,
                         last_played TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                         )''')
        # Сохраняем изменения
        await db.commit()

async def get_quiz_index(user_id):
     # Подключаемся к базе данных
     async with aiosqlite.connect(DB_NAME) as db:
        # Получаем запись для заданного пользователя
        async with db.execute('SELECT question_index FROM quiz_state WHERE user_id = (?)', (user_id, )) as cursor:
            # Возвращаем результат
            results = await cursor.fetchone()
            if results is not None:
                return results[0]
            else:
                return 0

async def update_quiz_index(user_id, index, is_correct=None):
    # Создаем соединение с базой данных (если она не существует, она будет создана)
    async with aiosqlite.connect(DB_NAME) as db:
        if is_correct is not None:
            # Вставляем новую запись или заменяем ее, если с данным user_id уже существует
            await db.execute('''INSERT OR REPLACE INTO quiz_state 
                             (user_id, question_index, correct_answers, total_questions) 
                             VALUES (?, ?,
                             COALESCE((SELECT correct_answers FROM quiz_state WHERE user_id = ?), 0) + ?,
                             COALESCE((SELECT total_questions FROM quiz_state WHERE user_id = ?), 0) + 1
                              )''', (user_id, index, user_id, 1 if is_correct else 0, user_id))
        else:
            await db.execute('''
                INSERT OR REPLACE INTO quiz_state (user_id, question_index)
                VALUES (?, ?)
            ''', (user_id, index))
            # Сохраняем изменения
        await db.commit()

async def get_user_stats(user_id):
    async with aiosqlite.connect(DB_NAME) as db:
        async with db.execute(
            'SELECT correct_answers, total_questions, last_played FROM quiz_state WHERE user_id = ?',
            (user_id,)
        ) as cursor:
            return await cursor.fetchone()