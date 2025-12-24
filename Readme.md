Telegram Quiz Bot - Python quiz

Bot a bot designed to test your knowledge of the Python programming language.
Bot name: @LhawkBot

Basic commands:
- `/start` - Start working with the bot, displays a welcome message and a "Start Game" button
- `/quiz` - Start a new Python quiz
- `/stats` - Show statistics of your answers (correct/total, last game)

Game process:
1. After the command `/quiz` or clicking the "Start Game" button, the bot asks questions
2. Each question has 3-4 answer options in the form of inline buttons
3. After selecting an answer, the bot shows:
 - The selected option
 - Whether the answer is correct
 - The correct answer (if incorrect)
4. After completing all the questions, a notification is displayed indicating the end of the quiz