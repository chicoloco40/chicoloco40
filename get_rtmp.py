import asyncio
from telethon import TelegramClient
from telethon.tl.functions.phone import CreateGroupCallRequest, GetGroupCallStreamRtmpUrlRequest

API_ID = 12345678  # Your my.telegram.org API ID
API_HASH = "your_api_hash"
CHANNEL_USERNAME = "your_channel_username"

async def main():
    async with TelegramClient("cl40_session", API_ID, API_HASH) as client:
        channel = await client.get_entity(CHANNEL_USERNAME)
        
        # Start a scheduled/inactive group call (live stream) if one isn't active
        try:
            await client(CreateGroupCallRequest(peer=channel, rtmp_stream=True))
        except Exception:
            pass  # Stream room already exists

        # Fetch the RTMPS URL and Stream Key
        rtmp_info = await client(GetGroupCallStreamRtmpUrlRequest(
            peer=channel,
            revoke=False  # Set True if you ever need to reset the key
        ))
        
        full_rtmp = f"{rtmp_info.url}{rtmp_info.key}"
        print(f"Server URL: {rtmp_info.url}")
        print(f"Stream Key: {rtmp_info.key}")
        print(f"Full FFmpeg Target: {full_rtmp}")

asyncio.run(main())
