# failover.py

from config import OWNER_ID, MAIN_CHANNEL, COMMAND_GROUP_ID
from state import switch_next_channel


async def process_failover(context, old_channel):

    bot = context.bot

    new_channel = switch_next_channel()

    text = (
        "⚠ Code Channel BANNED!\n\n"
        f"Old: {old_channel['link']}\n"
        
        f"JOIN NEW: {new_channel['link']}"
    )

    try:
        await bot.send_message(OWNER_ID, text)
    except:
        pass

    try:
        await bot.send_message(MAIN_CHANNEL, text)
    except:
        pass

    try:
        await bot.send_message(old_channel["id"], text)
    except:
        pass

    try:
        await bot.send_message(COMMAND_GROUP_ID, f"/addchat {new_channel['id']}")
    except:
        pass
