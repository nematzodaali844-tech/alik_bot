from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes, MessageHandler, filters
import json

ADMIN_ID = 8831297879
WEB_URL = "https://cool-torrone-c8aaea.netlify.app"
TOKEN = "9195780736:AAHZgAYO4pRjnhzDEi5NzVHVDVJ-sC5gyHo"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🛒 Мағоза - Донат кардан", web_app=WebAppInfo(url=WEB_URL))],
        [InlineKeyboardButton("⚙️ Настройка ФФ «Хасосият»", callback_data="nastroyka")],
        [InlineKeyboardButton("👤 Профил", callback_data="profil"), InlineKeyboardButton("ℹ️ Маълумот", callback_data="info")],
        [InlineKeyboardButton("📞 Дастгирӣ", url="https://t.me/ismoil_ejje")],
        [InlineKeyboardButton("⭐ Баҳо ва назарҳо", url="https://t.me/alik_top_tjk")],
    ]
    text = (
        "⚡ Иҷрои фармоиш: худкор, то 1 дақиқа\n"
        "✅ Иловашавии худкор\n"
        "🔒 Бехатар — танҳо UID лозим аст, бе парол ва код\n\n"
        "💳 Пардохт: Душанбе Сити\n"
        "Карта: 112 999451\n\n"
        "⬇️ Мағозаро кушо ва донат кун 🎮:"
    )
    await update.message.reply_text(text, reply_markup=InlineKeyboardMarkup(keyboard))

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    user = query.from_user

    if query.data == "profil":
        await query.message.reply_text(
            f"👤 Профил\n\n"
            f"🆔 ID: {user.id}\n"
            f"👤 Ном: {user.first_name}\n"
            f"🔗 Username: @{user.username if user.username else 'нест'}"
        )
    elif query.data == "info":
        await query.message.reply_text(
            "ℹ️ Маълумот\n\n"
            "💎 Донат бо Душанбе Сити\n"
            "💳 Карта: 112 999451\n\n"
            "1. Мағозаро кушо\n"
            "2. Пакетро интихоб кун\n"
            "3. UID-и худро навиш\n"
            "4. Пардохт кун ва чекро фирист\n"
            "5. Дар 1-5 дақиқа алмаз меояд!"
        )
    elif query.data == "nastroyka":
        await query.message.reply_text(
            "⚙️ Настройка ФФ «Хасосият»\n\n"
            "Ба зудӣ дар ин ҷо настройкаҳои тайёр мегузорем!\n"
            "Барои ҳозир ба дастгирӣ навиш: @ismoil_ejje"
        )

async def webapp(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        data = json.loads(update.message.web_app_data.data)
    except:
        data = {}
    user = update.effective_user
    tovar = data.get('tovar', 'номалум')
    uid = data.get('uid', 'номалум')

    text_admin = (
        f"🧾 Фармоиш аз Web App!\n\n"
        f"Аз: @{user.username if user.username else 'нест'} | ID: {user.id}\n"
        f"Товар: {tovar}\n"
        f"UID: {uid}"
    )
    await context.bot.send_message(chat_id=ADMIN_ID, text=text_admin)

    await update.message.reply_text(
        f"✅ Фармоиш қабул шуд!\n\n"
        f"Товар: {tovar}\n"
        f"UID: {uid}\n\n"
        f"💳 Пардохт: Душанбе Сити\n"
        f"Карта: 112 999451\n\n"
        f"Чекро ҳамин ҷо фирист, дар 1-5 дақиқа алмаз мепартоем 💎"
    )

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))
    app.add_handler(MessageHandler(filters.StatusUpdate.WEB_APP_DATA, webapp))
    print("Бот кор мекунад... ✅")
    app.run_polling()

if __name__ == "__main__":
    main()
