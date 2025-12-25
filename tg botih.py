import os
import random
import logging
from datetime import datetime
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from dotenv import load_dotenv


# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler("bot.log", encoding="utf-8"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# Загружаем переменные из .env
load_dotenv()

# Инициализация бота и диспетчера
bot = Bot(token=os.getenv("BOT_TOKEN"))
dp = Dispatcher()


predictions = [
    "Вас ждёт неожиданная удача в ближайшие дни.",
    "Скоро вы встретите человека, который изменит вашу жизнь.",
    "Путешествие принесёт вам новые возможности.",
    "Ваши усилия наконец принесут плоды — будьте терпеливы.",
    "Сегодня лучший день для начала нового проекта.",
    "Следите за знаками — они укажут верный путь.",
    "Финансовая стабильность уже на горизонте.",
    "Общение с друзьями подарит вам вдохновение.",
    "Не бойтесь рисковать — удача на вашей стороне.",
    "Вас ожидает приятный сюрприз от близкого человека.",
    "Новые знания откроют перед вами двери.",
    "Здоровье укрепится благодаря правильным привычкам.",
    "Ваша идея станет началом большого дела.",
    "Впереди — время гармонии и душевного покоя.",
    "Смелость приведёт вас к долгожданному успеху.",
    
    "Судьба готовит вам неожиданный поворот — примите его с открытым сердцем.",
    "Важное решение, принятое сейчас, определит ваш путь на годы вперёд.",
    "Кто-то тайно восхищается вами — скоро это станет очевидным.",
    "Ваш талант наконец получит заслуженное признание.",
    "Маленькая случайность приведёт к большим переменам.",
    "Вам откроется тайна, которая изменит взгляд на прошлое.",
    "Сейчас — время отпустить старое, чтобы освободить место для нового.",
    "Ваш смех станет для кого-то лучиком света в тёмный день.",
    "Неожиданное предложение откроет дверь в новую сферу деятельности.",
    "Вы найдёте то, что давно искали — но не там, где ожидали.",
    "Слова, сказанные вами сегодня, запомнятся на долгие годы.",
    "Ваша интуиция подскажет верный ответ — доверьтесь ей.",
    "В скором времени вы обретёте то, о чём даже не смели мечтать.",
    "Череда мелких совпадений приведёт к грандиозному результату.",
    "Мир готовит для вас подарок — оставайтесь открытыми к чудесам."
]
# Словарь для хранения истории предсказаний (user_id → список предсказаний)
user_history = {}

# Создание клавиатуры с кнопкой
def get_keyboard():
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Ещё предсказание")]
        ],
        resize_keyboard=True,
        one_time_keyboard=False
    )
    return keyboard

# Хэндлер для команды /start
@dp.message(Command("start"))
async def send_welcome(message: types.Message):
    user_id = message.from_user.id
    username = message.from_user.username or "нет имени"
    
    # Инициализируем историю для нового пользователя
    if user_id not in user_history:
        user_history[user_id] = []
    
    prediction = random.choice(predictions)
    user_history[user_id].append({
        "timestamp": datetime.now().isoformat(),
        "prediction": prediction
    })
    
    logger.info(f"Пользователь {user_id} (@{username}) запустил бота и получил предсказание: {prediction}")
    
    await message.answer(
        f"Добро пожаловать! Ваше предсказание:\n\n{prediction}",
        reply_markup=get_keyboard()
    )

# Хэндлер для кнопки «Ещё предсказание»
@dp.message(F.text == "Ещё предсказание")
async def send_another_prediction(message: types.Message):
    user_id = message.from_user.id
    username = message.from_user.username or "нет имени"
    
    if user_id not in user_history:
        user_history[user_id] = []
    
    prediction = random.choice(predictions)
    user_history[user_id].append({
        "timestamp": datetime.now().isoformat(),
        "prediction": prediction
    })
    
    logger.info(f"Пользователь {user_id} (@{username}) запросил ещё предсказание: {prediction}")
    
    await message.answer(prediction, reply_markup=get_keyboard())

# Запуск бота
async def main():
    logger.info("Бот запущен и начинает опрос сервера...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())