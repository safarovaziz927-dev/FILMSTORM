from aiogram import Bot, Dispatcher, executor, types
import os

TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

MOVIES = {
    "65": "https://t.me/kanal_nomi/123"
}

@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    await message.answer("🎬 Assalomu alaykum!\nKino kodini yuboring.")

@dp.message_handler()
async def movie(message: types.Message):
    code = message.text.strip()
    if code in MOVIES:
        await message.answer(f"🎥 Mana kino:\n{MOVIES[code]}")
    else:
        await message.answer("❌ Bunday kino topilmadi")

executor.start_polling(dp)
