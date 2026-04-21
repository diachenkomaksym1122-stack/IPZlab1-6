import telebot
import random
import time
from datetime import datetime

TOKEN = "8798642077:AAGQTL3vORPpbX2ZZE7qd9jpM9MHxYUpu6c"
bot = telebot.TeleBot(TOKEN)

user_data = {}

questions = [
    {
        "q": "Що таке Python?",
        "options": ["Мова програмування", "ОС", "Браузер", "База даних"],
        "answer": 0
    },
    {
        "q": "Що таке ООП?",
        "options": ["Об'єктно-орієнтоване програмування", "Тип змінної", "Бібліотека", "Фреймворк"],
        "answer": 0
    },
    {
        "q": "Яка структура даних є незмінною?",
        "options": ["list", "dict", "tuple", "set"],
        "answer": 2
    },
    {
        "q": "Яка функція виводить текст?",
        "options": ["print()", "input()", "len()", "type()"],
        "answer": 0
    },
    {
        "q": "Що робить len()?",
        "options": ["Рахує довжину", "Друкує", "Вводить", "Сортує"],
        "answer": 0
    },
    {
        "q": "Що таке клас?",
        "options": ["Шаблон об'єкта", "Функція", "Цикл", "Змінна"],
        "answer": 0
    },
    {
        "q": "Що таке self?",
        "options": ["Посилання на об'єкт", "Змінна", "Метод", "Тип"],
        "answer": 0
    },
    {
        "q": "Який цикл існує в Python?",
        "options": ["for", "loop", "repeat", "iterate"],
        "answer": 0
    },
    {
        "q": "Що таке pip?",
        "options": ["Менеджер пакетів", "Компілятор", "Інтерпретатор", "IDE"],
        "answer": 0
    },
    {
        "q": "Що повертає input()?",
        "options": ["string", "int", "bool", "list"],
        "answer": 0
    }
]

@bot.message_handler(commands=['start'])
def start(message):
    q_list = questions.copy()
    random.shuffle(q_list)
    user_data[message.chat.id] = {
        "questions": q_list,
        "current": 0,
        "score": 0,
        "start_time": time.time()
    }
    send_question(message.chat.id)

def send_question(chat_id):
    data = user_data[chat_id]
    if data["current"] < len(data["questions"]):
        q = data["questions"][data["current"]]
        markup = telebot.types.ReplyKeyboardMarkup(one_time_keyboard=True)
        for opt in q["options"]:
            markup.add(opt)
        bot.send_message(chat_id, q["q"], reply_markup=markup)
    else:
        finish_test(chat_id)

@bot.message_handler(func=lambda message: True)
def answer(message):
    data = user_data.get(message.chat.id)
    if not data:
        return

    q = data["questions"][data["current"]]
    if message.text == q["options"][q["answer"]]:
        data["score"] += 1
        bot.send_message(message.chat.id, "✅ Правильно!")
    else:
        bot.send_message(message.chat.id, f"❌ Неправильно! Правильна відповідь: {q['options'][q['answer']]}")

    data["current"] += 1
    send_question(message.chat.id)

def finish_test(chat_id):
    data = user_data[chat_id]
    end_time = time.time()
    duration = int(end_time - data["start_time"])

    result = f"""
Тест завершено!
Бал: {data['score']}/10
Дата: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
Тривалість: {duration} сек
"""
    bot.send_message(chat_id, result)

bot.polling()
