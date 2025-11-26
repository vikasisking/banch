# main.py

from telegram.ext import (
    ApplicationBuilder,
    CommandHandler
)
from config import BOT_TOKEN, CHECK_INTERVAL
from checker import scan
from state import get_active_channel


async def cmd_start(update, ctx):
    c = get_active_channel()
    await update.message.reply_text(f"Active: {c['link']}")


def main():

    app = (
        ApplicationBuilder()
        .token(BOT_TOKEN)
        .build()
    )

    app.add_handler(CommandHandler("start", cmd_start))

    app.job_queue.run_repeating(scan, interval=CHECK_INTERVAL, first=5)

    app.run_polling()


if __name__ == "__main__":
    main()
