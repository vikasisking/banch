# checker.py

from state import get_active_channel
from failover import process_failover


async def scan(context):

    bot = context.bot

    active = get_active_channel()

    try:
        await bot.get_chat(active["id"])
        print("OK:", active["id"])
    except:
        print("BANNED:", active["id"])
        await process_failover(context, active)
