import telebot  # библиотека telebot
from config import token  # импорт токена

bot = telebot.TeleBot(token)


# ---------- /start ----------
@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Привет! Я бот для управления чатом.")


# ---------- /ban (ручной бан в ответ на сообщение) ----------
@bot.message_handler(commands=['ban'])
def ban_user(message):
    if not message.reply_to_message:
        bot.reply_to(
            message,
            "Эта команда должна быть использована в ответ на сообщение пользователя, "
            "которого вы хотите забанить."
        )
        return

    chat_id = message.chat.id
    user_id = message.reply_to_message.from_user.id
    user_status = bot.get_chat_member(chat_id, user_id).status

    if user_status in ('administrator', 'creator'):
        bot.reply_to(message, "Невозможно забанить администратора.")
        return

    bot.ban_chat_member(chat_id, user_id)
    target = message.reply_to_message.from_user
    display_name = f"@{target.username}" if target.username else target.first_name
    bot.reply_to(message, f"Пользователь {display_name} был забанен.")


# ---------- Автобан за ссылки ----------
# ВАЖНО: этот хэндлер должен идти ПОСЛЕ командных,
# иначе он будет перехватывать /start и /ban.
@bot.message_handler(func=lambda message: True)
def ban_for_links(message):
    # У голосовых, фото и прочих не-текстовых сообщений text = None
    if not message.text:
        return

    if "https://" not in message.text:
        return

    if not message.from_user:
        return

    chat_id = message.chat.id
    user_id = message.from_user.id
    user_status = bot.get_chat_member(chat_id, user_id).status

    if user_status in ('administrator', 'creator'):
        bot.reply_to(message, "Невозможно забанить администратора.")
        return

    bot.ban_chat_member(chat_id, user_id)
    display_name = f"@{message.from_user.username}" if message.from_user.username else message.from_user.first_name
    bot.reply_to(message, f"Пользователь {display_name} был забанен за отправку ссылки.")


# ---------- Приветствие новых участников ----------
@bot.message_handler(content_types=['new_chat_members'])
def greet_new_members(message):
    chat_id = message.chat.id

    # new_chat_members — это СПИСОК, за одно событие может добавиться несколько человек
    for member in message.new_chat_members:
        if member.is_bot:
            continue

        display_name = f"@{member.username}" if member.username else member.first_name
        bot.send_message(
            chat_id,
            f"Добро пожаловать, {display_name}! Я принял нового пользователя."
        )


# ---------- (опционально) одобрение заявок на вступление ----------
# Нужен только если в чате включён режим «одобрение заявок».
# В обычном чате это событие не срабатывает.
@bot.chat_join_request_handler()
def approve_join_request(request):
    bot.approve_chat_join_request(request.chat.id, request.from_user.id)
    display_name = f"@{request.from_user.username}" if request.from_user.username else request.from_user.first_name
    bot.send_message(request.chat.id, f"Заявка от {display_name} одобрена.")


bot.infinity_polling(none_stop=True)
