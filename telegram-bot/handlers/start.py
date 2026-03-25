from telegram import Update
from telegram.ext import ContextTypes

async def start_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Welcome! This bot requires a license key to use.\n\n"
        "Use /login <your_key> to get started."
    )