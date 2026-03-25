import logging
from telegram.ext import ApplicationBuilder, CommandHandler
from dotenv import load_dotenv
import os
from db.database import init_db

from handlers.start import start_handler

load_dotenv()

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

def main():
    token = os.getenv('BOT_TOKEN')
    init_db()
    
    app = ApplicationBuilder().token(token).build()

    app.add_handler(CommandHandler('start', start_handler))
    print("Bot is running...")
    app.run_polling()

if __name__ == '__main__':
    main()