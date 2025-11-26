from telethon import TelegramClient, events

# ================== CONFIG ==================
api_id = 123456          # yaha apna api_id daalo
api_hash = "YOUR_API_HASH_HERE"  # yaha apna api_hash daalo
session_name = "mirror_userbot"  # session file ka naam

# Yaha pe apne target group ka EXACT naam daalo (Title jaisa Telegram me dikhta hai)
TARGET_GROUP_NAME = "Your Target Group Name"
# ============================================

client = TelegramClient(session_name, api_id, api_hash)


@client.on(events.NewMessage)
async def mirror_message(event):
    # 1) Sirf groups me kaam kare
    if not event.is_group:
        return

    # 2) Sirf target group me kaam kare (title se match)
    chat = await event.get_chat()
    if not hasattr(chat, "title"):
        return

    if chat.title != TARGET_GROUP_NAME:
        return

    # 3) Apne khud ke message ignore kare, warna infinite loop ho jayega
    if event.out:  # out = khud ke bheje huye messages
        return

    # 4) Ab same message wapas send karo
    # Text + Media dono handle karte hain
    message = event.message

    # Agar media hai (photo, video, document, etc.)
    if message.media:
        # Caption + file send karenge
        caption = message.message or ""  # text part
        await client.send_file(
            entity=event.chat_id,
            file=message.media,
            caption=caption
        )
    else:
        # Sirf text message
        if message.message:  # agar text hai
            await client.send_message(
                entity=event.chat_id,
                message=message.message
            )


def main():
    print(">> Mirror Userbot start ho raha hai...")
    print(f">> Target Group: {TARGET_GROUP_NAME}")
    with client:
        client.run_until_disconnected()


if __name__ == "__main__":
    main()
