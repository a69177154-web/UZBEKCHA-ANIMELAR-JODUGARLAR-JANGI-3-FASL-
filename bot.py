mport requests
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
import os

TOKEN = os.getenv("8269335855:AAF1roA9dJFEWZeeGkTk6DCVljAgqu03DiI")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Anime bot ishlayapti 🎌")

async def anime(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = "https://api.jikan.moe/v4/random/anime"
    res = requests.get(url).json()

    title = res["data"]["title"]
    image = res["data"]["images"]["jpg"]["image_url"]

    await update.message.reply_photo(photo=image, caption=title)

app = ApplicationBuilder().token(8269335855:AAF1roA9dJFEWZeeGkTk6DCVljAgqu03DiI).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("anime", anime))

app.run_polling()

