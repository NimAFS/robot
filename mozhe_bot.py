# 8368557330:AAEUOj9MxorEQqwe7dQWM8zAYPSS0NzBVEs

import telebot
from telebot import TeleBot, types
ADMIN_ID = 1714360542 

API_TOKEN = "8368557330:AAEUOj9MxorEQqwe7dQWM8zAYPSS0NzBVEs"

bot = telebot.TeleBot(API_TOKEN)


x = "نوبت دهی"
y = "لیست قیمت اکستنشن ها"


@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, """
سلام خوشگلم
چجوری میتونم کمکت کنم؟
/help
""")

@bot.message_handler(commands=['help'])
def handle_menu_choice(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    list = ["لیست قیمت اکستنشن ها", "نوبت دهی"]
    for l in list:
        markup.add(l)
    bot.send_message(message.chat.id, "گزینه مورد نظر خود را انتخاب کنید..", reply_markup=markup)
    if message == x:
        bot.register_next_step_handler(message, choose_day)
    if message == y:
        bot.register_next_step_handler(message, send_message)


@bot.message_handler(commands=["cash"])
def send_message(message):
    bot.send_message(message.chat.id, """
اکستنشن کلاسیک 380
اکستنشن اسپایکی485
اکستنشن والیوم 550
ترمیم همکار350
                     """)


# ***************************

# دستور اصلی
@bot.message_handler(commands=["day_time"])
def choose_day(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    days = ["شنبه", "یکشنبه", "دوشنبه", "سه‌شنبه", "چهارشنبه", "پنج‌شنبه"]
    for d in days:
        markup.add(d)
    bot.send_message(message.chat.id, "📅 روز مورد نظر خودت رو انتخاب کن:", reply_markup=markup)
    bot.register_next_step_handler(message, choose_hour)

# مرحله انتخاب ساعت
def choose_hour(message):
    selected_day = message.text
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    hours = ["12-2", "3-5", "7-9"]
    for h in hours:
        markup.add(h)
    bot.send_message(message.chat.id, f"⏰ ساعت مورد نظر در {selected_day} رو انتخاب کن:", reply_markup=markup)
    bot.register_next_step_handler(message, confirm_appointment, selected_day)

# مرحله تأیید
def confirm_appointment(message, selected_day):
    selected_hour = message.text
    user = message.from_user
    full_name = f"{user.first_name or ''} {user.last_name or ''}".strip()
    username = f"@{user.username}" if user.username else "ندارد"
    
    # پیام تایید برای کاربر
    bot.send_message(
        message.chat.id,
        f"✅ نوبت شما ثبت شد!\n\n📅 روز: {selected_day}\n⏰ ساعت: {selected_hour}\n\nمنتظرت هستیم 🌸",
        reply_markup=types.ReplyKeyboardRemove()
    )

    # پیام اطلاع برای ادمین
    bot.send_message(
        ADMIN_ID,
        f"📢 نوبت جدید ثبت شد:\n"
        f"👤 نام: {full_name}\n"
        f"🔗 یوزرنیم: {username}\n"
        f"🆔 آیدی عددی: {user.id}\n"
        f"📅 روز: {selected_day}\n"
        f"⏰ ساعت: {selected_hour}"
    )


print("**** ROBOT STARTING ****")
bot.polling()