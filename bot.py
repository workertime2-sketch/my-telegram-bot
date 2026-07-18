from telegram import Update, KeyboardButton, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = "8854665055:AAFW2YI5TGli7e1eJix3N1kT4kOZaSNPzAo"
ADMIN_ID = 1436083515

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[KeyboardButton("📱 ارسال شماره", request_contact=True)]]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True, one_time_keyboard=True)

    await update.message.reply_text(
        "شماره خود را وارد کنید:",
        reply_markup=reply_markup
    )

async def contact(update: Update, context: ContextTypes.DEFAULT_TYPE):
    phone = update.message.contact.phone_number
    user = update.message.from_user

    text = f"""
شماره جدید دریافت شد

نام: {user.full_name}
آیدی: {user.id}
شماره: {phone}
"""

    await context.bot.send_message(chat_id=ADMIN_ID, text=text)
    await update.message.reply_text("✅ شماره شما ثبت شد.")

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.CONTACT, contact))

app.run_polling()