import os
import logging
from aiogram import Bot, Dispatcher, executor, types
from aiohttp import web
import asyncio

# إعدادات الـ Logging للمراقبة
logging.basicConfig(level=logging.INFO)

# توكن البوت الأساسي (صانع البوتات) - ضع التوكن الخاص بك هنا
API_TOKEN = 'YOUR_BOT_TOKEN_HERE'

bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

# قاعدة بيانات وهمية لتخزين التوكنات المصنوعة (يمكنك تطويرها لاحقاً)
SUB_BOTS = {}

@dp.message_handler(commands=['start'])
async def send_welcome(message: types.Message):
    await message.reply("أهلاً بك في صانع بوتات التواصل الخاص بـ Musashi!\nأرسل توكن بوتك الآن ليتم تشغيله فوراً.")

@dp.message_handler()
async def handle_token(message: types.Message):
    token = message.text.strip()
    
    # تحقق بسيط من شكل التوكن
    if ":" in token and len(token) > 20:
        await message.answer("جاري تشغيل بوت التواصل الخاص بك...")
        # هنا يتم تشغيل البوت الفرعي (يمكنك إضافة منطق التشغيل الكامل هنا)
        SUB_BOTS[token] = True
        await message.answer("🤖 تم تشغيل البوت بنجاح وهو يعمل الآن!")
    else:
        await message.answer("❌ عذراً، هذا التوكن غير صحيح. يرجى إرسال توكن حقيقي من @BotFather")

# --- الويب سيرفر الخاص بالاستضافة (مهم لـ Render) ---
async def handle_home(request):
    return web.Response(text="Bot is running completely fine!")

async def start_web_server():
    app = web.Application()
    app.router.add_get('/', handle_home)
    runner = web.AppRunner(app)
    await runner.setup()
    
    # يعطي المنفذ تلقائياً في متغير PORT الخاص بـ Render، وإذا لم يجده يعمل على 8080
    port = int(os.environ.get("PORT", 8080))
    site = web.TCPSite(runner, '0.0.0.0', port)
    await site.start()

async def main():
    # تشغيل الويب سيرفر بالتزامن مع البوت
    await start_web_server()
    print("🤖 السيرفر والبوت يعملان معاً...")
    
    # بدء استقبال الرسائل للبوت الأساسي
    try:
        await dp.start_polling()
    finally:
        await bot.close()

if __name__ == '__main__':
    asyncio.run(main())
