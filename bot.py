import telebot
from telebot import types
import time
from flask import Flask
import threading

# ==========================
# НАСТРОЙКИ
# ==========================

BOT_TOKEN = "8323892624:AAEWPK0Nslj7IgTiSV2vEphH408F4-_2DGU"
SUPPORT_CHAT_ID = -5175380699
ADMIN_ID = 8490520098
REVIEW_LINK = "https://t.me/your_review_group"

bot = telebot.TeleBot(BOT_TOKEN)
last_client_id = {}

# ==========================
# КЛАВИАТУРА ДЛЯ КЛИЕНТА
# ==========================

def client_menu():
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add("🎨 Создать аватарку")
    kb.add("💳 Оплатить")
    kb.add("💠 Оплачено")
    kb.add("✅ Аватарка получена")
    kb.add("❓ Помощь")
    return kb

# ==========================
# КЛАВИАТУРА ДЛЯ АДМИНА
# ==========================

def admin_menu():
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add("📤 Отправить аватарку клиенту")
    return kb

# ==========================
# /start
# ==========================

@bot.message_handler(commands=['start'])
def start(message):
    if message.chat.id == ADMIN_ID:
        bot.send_message(
            ADMIN_ID,
            "🔧 *Админ-панель активирована!*\n\n"
            "Готов работать. Выберите действие ниже 👇",
            parse_mode="Markdown",
            reply_markup=admin_menu()
        )
    else:
        bot.send_message(
            message.chat.id,
            "👋 *Добро пожаловать!*\n\n"
            "Я помогу вам получить стильную, современную и уникальную аватарку.\n"
            "Мы подходим к каждому клиенту с вниманием и заботой ❤️\n\n"
            "Выберите действие ниже, чтобы начать 👇",
            parse_mode="Markdown",
            reply_markup=client_menu()
        )

# ==========================
# ОБРАБОТКА КЛИЕНТСКИХ КНОПОК
# ==========================

@bot.message_handler(func=lambda m: m.chat.id != ADMIN_ID and m.text == "🎨 Создать аватарку")
def create_avatar(message):
    bot.send_message(
        message.chat.id,
        "✨ Отлично! Напишите, какой образ вы хотите.\n\n"
        "Можете указать:\n"
        "• внешность\n"
        "• стиль\n"
        "• эмоции\n"
        "• атмосферу\n"
        "• одежду\n\n"
        "Чем подробнее — тем лучше получится результат 💛",
        parse_mode="Markdown"
    )

@bot.message_handler(func=lambda m: m.chat.id != ADMIN_ID and m.text == "💳 Оплатить")
def pay(message):
    bot.send_message(
        message.chat.id,
        "💳 *Оплата заказа*\n\n"
        "Для продолжения, пожалуйста, отправьте *1 USDT* через CryptoBot.\n\n"
        "👤 Администратор для оплаты: *@Viator259*\n"
        "⚠️ Оплата принимается *только через CryptoBot* — это безопасно и удобно.\n\n"
        "После оплаты нажмите кнопку «💠 Оплачено» ✨",
        parse_mode="Markdown"
    )

@bot.message_handler(func=lambda m: m.chat.id != ADMIN_ID and m.text == "💠 Оплачено")
def paid(message):
    bot.send_message(
        message.chat.id,
        "💠 *Спасибо!* Ваше сообщение об оплате получено.\n"
        "Мы проверим перевод и продолжим работу над вашей аватаркой ✨",
        parse_mode="Markdown"
    )

    bot.send_message(
        ADMIN_ID,
        f"💠 Клиент `{message.chat.id}` отметил, что *оплатил заказ*.",
        parse_mode="Markdown"
    )

@bot.message_handler(func=lambda m: m.chat.id != ADMIN_ID and m.text == "❓ Помощь")
def help_message(message):
    bot.send_message(
        message.chat.id,
        "❓ *Помощь*\n\n"
        "• Чтобы создать аватарку — нажмите «Создать аватарку»\n"
        "• Чтобы оплатить — нажмите «Оплатить»\n"
        "• После оплаты — нажмите «Оплачено»\n"
        "• После получения аватарки — нажмите «Аватарка получена»\n\n"
        "Если что-то непонятно — просто напишите мне, я всегда рядом 💛",
        parse_mode="Markdown"
    )

@bot.message_handler(func=lambda m: m.chat.id != ADMIN_ID and m.text == "✅ Аватарка получена")
def avatar_received(message):
    bot.send_message(
        message.chat.id,
        "🎉 *Спасибо, что воспользовались нашим сервисом!* \n\n"
        "Если вам всё понравилось — оставьте, пожалуйста, отзыв:\n"
        f"{REVIEW_LINK}\n\n"
        "Ваше мнение помогает нам становиться лучше 💛",
        parse_mode="Markdown"
    )

# ==========================
# Клиент → Группа + Лог админу
# ==========================

@bot.message_handler(func=lambda m: m.chat.id != ADMIN_ID and m.chat.id != SUPPORT_CHAT_ID and m.text not in ["🎨 Создать аватарку", "💳 Оплатить", "💠 Оплачено", "❓ Помощь", "✅ Аватарка получена"])
def forward_to_group(message):
    user_id = message.chat.id
    username = message.from_user.username or "без username"
    text = message.text

    msg = bot.send_message(
        SUPPORT_CHAT_ID,
        f"✨ Создай современную аватарку по этому описанию:\n{text}"
    )

    last_client_id[msg.message_id] = user_id

    bot.send_message(
        user_id,
        "✨ Ваше описание отправлено художнику!\n"
        "💳 После оплаты вы получите готовую аватарку.\n"
        "Спасибо, что доверяете нам 💛",
        parse_mode="Markdown"
    )

    bot.send_message(
        ADMIN_ID,
        "🆕 *Новый заказ!* 🔥\n"
        "━━━━━━━━━━━━━━\n"
        f"👤 *ID клиента:* `{user_id}`\n"
        f"🔗 *Username:* @{username}\n\n"
        f"📝 *Пожелания:*\n{text}\n"
        "━━━━━━━━━━━━━━",
        parse_mode="Markdown"
    )

# ==========================
# АДМИН: РУЧНАЯ ОТПРАВКА АВАТАРКИ
# ==========================

@bot.message_handler(func=lambda m: m.chat.id == ADMIN_ID and m.text == "📤 Отправить аватарку клиенту")
def admin_send_avatar_button(message):
    bot.send_message(
        ADMIN_ID,
        "🔢 Введите *ID клиента*, которому нужно отправить фото:",
        parse_mode="Markdown"
    )
    bot.register_next_step_handler(message, ask_for_photo)

def ask_for_photo(message):
    try:
        client_id = int(message.text)
    except:
        bot.send_message(ADMIN_ID, "❌ Неверный ID. Попробуйте снова.")
        return

    bot.send_message(
        ADMIN_ID,
        "📸 Теперь отправьте *фото*, которое нужно переслать клиенту.",
        parse_mode="Markdown"
    )
    bot.register_next_step_handler(message, lambda msg: forward_photo(msg, client_id))

def forward_photo(message, client_id):
    if not message.photo:
        bot.send_message(ADMIN_ID, "❌ Нужно отправить фото.")
        return

    file_id = message.photo[-1].file_id
    bot.send_photo(
        client_id,
        file_id,
        caption="📨 *Ваша аватарка готова!* 🎉\n\n"
                "Если хотите внести правки — просто напишите 💛",
        parse_mode="Markdown"
    )
    bot.send_message(ADMIN_ID, "✔ Аватарка отправлена клиенту.")

# ==========================
# ЗАПУСК БОТА
# ==========================

def run_bot():
    while True:
        try:
            bot.polling(none_stop=True, interval=0, timeout=20)
        except Exception as e:
            print("Ошибка:", e)
            time.sleep(3)

# ==========================
# ФЕЙКОВЫЙ ВЕБ-СЕРВЕР ДЛЯ RENDER
# ==========================

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is running"

def run_flask():
    app.run(host="0.0.0.0", port=10000)

# ==========================
# ПАРАЛЛЕЛЬНЫЙ ЗАПУСК
# ==========================

threading.Thread(target=run_bot).start()
threading.Thread(target=run_flask).start()