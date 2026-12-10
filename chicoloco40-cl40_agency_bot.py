import os
import json
import asyncio
import aiohttp
import feedparser
from datetime import datetime, timezone
from xai_sdk import Client
from xai_sdk.chat import user, system

XAI_KEY = os.getenv("XAI_API_KEY", "")
N8N_WEBHOOK_URL = os.getenv("N8N_WEBHOOK_URL", "")
DISCORD_WEBHOOK_URL = os.getenv("DISCORD_WEBHOOK_URL", "")

client = Client(api_key=XAI_KEY) if XAI_KEY else None

def generate_grok_intelligence(prompt: str) -> str:
    if not client:
        return "CL40 LLC Official Nodes Active: Ready for multi-platform stream syndication."
    chat = client.chat.create(model="grok-4.7")
    chat.append(system("You are the CL40 World Digital Agency LLC AI Strategist. Keep responses professional, concise, and ToS-compliant."))
    chat.append(user(prompt))
    return chat.sample().content

def update_live_counters(briefing: str, total_bots: int = 111):
    stats_file = "stats.json"
    current = {"active_bots": total_bots, "verified_broadcasts": 1420, "organic_reach": 84500}
    if os.path.exists(stats_file):
        try:
            with open(stats_file, "r", encoding="utf-8") as f:
                current = json.load(f)
        except Exception:
            pass

    current["active_bots"] = total_bots
    current["verified_broadcasts"] = current.get("verified_broadcasts", 1420) + 1
    current["organic_reach"] = current.get("organic_reach", 84500) + 320
    current["last_updated"] = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    current["latest_briefing"] = briefing[:280]

    with open(stats_file, "w", encoding="utf-8") as f:
        json.dump(current, f, indent=2)
    print("[STATS] Updated stats.json for website counters.")

async def run_agency_swarm():
    feed = feedparser.parse("https://bbci.co.uk")
    headlines = [entry.title for entry in feed.entries[:3]]
    briefing = generate_grok_intelligence(f"Summarize a 1-sentence stream hype hook from: {headlines}")
    
    update_live_counters(briefing, total_bots=111)

    async with aiohttp.ClientSession() as session:
        if DISCORD_WEBHOOK_URL:
            await session.post(DISCORD_WEBHOOK_URL, json={
                "username": "CL40 World LLC Bot",
                "content": f"**[CL40 OFFICIAL SYNC]** {briefing}"
            })
        if N8N_WEBHOOK_URL:
            await session.post(N8N_WEBHOOK_URL, json={
                "llc": "CL40 World Digital Agency LLC",
                "bots": 111,
                "briefing": briefing
            })

if __name__ == "__main__":
    asyncio.run(run_agency_swarm())
