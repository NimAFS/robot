
# # 8452889411:AAFmhSPct6JunfDXtAbaqLVwqwrgaTtT6u8

import telebot
API_TOKEN = "8452889411:AAFmhSPct6JunfDXtAbaqLVwqwrgaTtT6u8"

bot = telebot.TeleBot(API_TOKEN)

# @bot.message_handler(commands=["start"])
# def welcome(message):
#     # bot.send_message(message.chat.id, "سلام چطوری ؟")
#     bot.reply_to(message, "reply    :")
# # *******************************************************************************************************************************
# # *******************************************************************************************************************************
# # *******************************************************************************************************************************

# @bot.message_handler(commands=["start"])
# def handler_start(message):
#      bot.send_message(message.chat.id, "سلام چطوری؟؟؟؟")
#     # bot.reply_to(message, "chetori????!!!!!")
    
# @bot.message_handler(commands=["help"])
# def hanler_help(message):
#      bot.send_message(message.chat.id, "چطوری میتونم کمکت کنم؟؟؟؟")
#     # bot.reply_to(message,"joooooooon???!!")

# # @bot.message_handler(content_types=["audio"])
# # def handler_audio(message):
# #      bot.reply_to(message, "این یک پیام صوتی است.")
# # @bot.message_handler(content_types=["document"])
# # def hanler_document(message):
# #      bot.reply_to(message, "این یک داکیومنت یا فایل است.")

# @bot.message_handler(commands=["audio", "document"])
# def handler_audio_docs(message):
#     if message.audio:
#           bot.reply_to(message, "این یک پیام صوتی است")
    
#     elif message.document:
#          bot.reply_to(message, "این یک فایل است")


# bot.polling()
# ***********************************************************************************

import telebot
import yfinance as yf
import matplotlib.pyplot as plt
from io import BytesIO
import datetime

# token bot
TOKEN = "8452889411:AAFmhSPct6JunfDXtAbaqLVwqwrgaTtT6u8"
bot = telebot.TeleBot(TOKEN)

# لیست تیکرهای رایج
TICKERS = {
    "Forex": {
        "EUR/USD": "EURUSD=X",
        "GBP/USD": "GBPUSD=X",
        "USD/JPY": "JPY=X",
        "USD/CAD": "CAD=X",
        "USD/CHF": "CHF=X",
        "AUD/USD": "AUDUSD=X",
        "NZD/USD": "NZDUSD=X"
    },
    "Precious Metals": {
        "Gold": "GC=F",
        "Silver": "SI=F",
        "Platinum": "PL=F",
        "Palladium": "PA=F"
    },
    "Cryptocurrency": {
        "Bitcoin": "BTC-USD",
        "Ethereum": "ETH-USD",
        "Tether": "USDT-USD",
        "Binance Coin": "BNB-USD",
        "Cardano": "ADA-USD",
        "Solana": "SOL-USD",
        "Ripple": "XRP-USD"
    }
}

# دستور /start
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, """
سلام خوش اومدی ❤️
برای دیدن دستورات از /List استفاده کن
""")

# دستور /List
@bot.message_handler(commands=["List"])
def send_List(message):
    bot.reply_to(message, """
/time_to_Day   → زمان فعلی
از لیست زیر تیکر دلخواهت رو وارد کن :

*FOREX*  :
EUR/USD : یورو🇪🇺
GBP/USD : پوند🇬🇧
USD/JPY : ین ژاپن🇯🇵
USD/CAD : دلار کانادا🇨🇦
USD/CHF : فرانک سوییس🇨🇭
AUD/USD : دلار استرالیا🇦🇺
NZD/USD : دلار نیوزلند🇳🇿
                 
*PRECIOUS METALS*  :        
Gold : 🥇 طلا
Silver : 🥈 نقره
Platinum : ⚪ پلاتین
Palladium : ⚙️ پالادیوم

""")

# دستور /time_to_Day
@bot.message_handler(commands=["time_to_Day"])
def send_time(message):
    bot.reply_to(message, datetime.datetime.now())

# هندلر برای گرفتن تیکر از کاربر
@bot.message_handler(func=lambda message: True)
def send_chart(message):
    user_input = message.text.strip()
    ticker_symbol = None

    # جستجو در دیکشنری تیکرها
    for category, items in TICKERS.items():
        if user_input in items:
            ticker_symbol = items[user_input]
            break
    # اگر مستقیم تیکر Yahoo Finance وارد شد
    if not ticker_symbol:
        ticker_symbol = user_input  # فرض می‌کنیم کاربر تیکر درست وارد کرده

    try:
        # تاریخ‌ها: 7 روز قبل تا دیروز
        end_date = datetime.datetime.now() - datetime.timedelta(days=1)
        start_date = end_date - datetime.timedelta(days=7)

        # دانلود دیتا
        data = yf.download(ticker_symbol, start=start_date, end=end_date, interval="1h")

        if data.empty:
            bot.reply_to(message, "دیتا پیدا نشد ❌\nممکنه تیکر اشتباه باشه یا داده موجود نباشه.")
            return

        # محاسبه SMA
        data["SMA"] = data["Close"].rolling(window=24).mean()

        # رسم نمودار
        plt.figure(figsize=(10, 5))
        plt.plot(data.index, data["Close"], label="Price")
        plt.plot(data.index, data["SMA"], label="SMA (24h)", linestyle="--")
        plt.title(f"{ticker_symbol} (7 Days until Yesterday)")
        plt.xlabel("Date")
        plt.ylabel("Price")
        plt.legend()
        plt.grid(True)

        # ارسال تصویر بدون ذخیره روی دیسک
        buf = BytesIO()
        plt.savefig(buf, format='png')
        buf.seek(0)
        plt.close()
        bot.send_photo(message.chat.id, buf)
        buf.close()

    except Exception as e:
        bot.reply_to(message, f"خطا رخ داد ❌\n{e}")

print("**** ROBOT STARTING ****")
bot.polling(none_stop=True)