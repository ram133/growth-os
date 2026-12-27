# Local script template — you must run this yourself
# Requires: pip install telethon
# You need your own Telegram API ID + hash from https://my.telegram.org
# This does NOT run from GitHub Actions (no account access here).

import asyncio
from telethon import TelegramClient
from telethon.tl.functions.channels import CreateChannelRequest

API_ID = 0          # replace with your api_id
API_HASH = ""       # replace with your api_hash
PHONE = ""          # your phone number

# Category list matching the GitHub Pages structure
CHANNELS = [
    "Guam Youth · Polls · Daily Voice",
    "Digital Factory · Templates · Free Kits",
    "AI · News · Free Daily",
    "Pacific · Local · Events",
    # add more here
]

async def main():
    client = TelegramClient("session", API_ID, API_HASH)
    await client.start(phone=PHONE)
    for title in CHANNELS:
        try:
            result = await client(CreateChannelRequest(
                title=title,
                about=f"Free channel matching Growth OS page: {title}",
                megagroup=False  # False = channel, True = supergroup
            ))
            print(f"Created: {title} -> {result.chats[0].id}")
        except Exception as e:
            print(f"Failed {title}: {e}")
    await client.disconnect()

if __name__ == "__main__":
    asyncio.run(main())
