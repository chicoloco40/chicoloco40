import os
import json
import asyncio
import aiohttp
import feedparser
from xai_sdk import Client
from xai_sdk.chat import user, system

# 1. Initialize xAI Grok Client (Reads XAI_API_KEY from GitHub Secrets / Env)
XAI_KEY = os.getenv("XAI_API_KEY", "")
N8N_WEBHOOK_URL = os.getenv("N8N_WEBHOOK_URL", "")
DISCORD_WEBHOOK_URL = os.getenv("DISCORD_WEBHOOK_URL", "")

client = Client(api_key=XAI_KEY) if XAI_KEY else None

def generate_grok_intelligence(prompt: str, role: str = "CL40 World AI Agency Chief Strategist") -> str:
    if not client:
        return "[SIMULATION MODE] Set XAI_API_KEY in GitHub Secrets to enable live Grok responses."
    
    chat = client.chat.create(model="grok-4.7")
    chat.append(system(role))
    chat.append(user(prompt))
    response = chat.sample()
    return response.content

def fetch_live_news(rss_url: str = "https://bbci.co.uk", limit: int = 3) -> list:
    feed = feedparser.parse(rss_url)
    headlines = []
    for entry in feed.entries[:limit]:
        headlines.append(f"- {entry.title} ({entry.link})")
    return headlines

async def dispatch_to_n8n(session: aiohttp.ClientSession, bot_id: int, payload: dict):
    if not N8N_WEBHOOK_URL:
        return f"Bot #{bot_id}: N8N_WEBHOOK_URL not set (Skipped)"
    async with session.post(N8N_WEBHOOK_URL, json={"bot_id": bot_id, **payload}) as resp:
        return f"Bot #{bot_id} -> n8n Status: {resp.status}"

async def dispatch_to_discord(session: aiohttp.ClientSession, title: str, message: str):
    if not DISCORD_WEBHOOK_URL:
        return "Discord: DISCORD_WEBHOOK_URL not set (Skipped)"
    data = {
        "username": "CL40 Agency AI Hub",
        "embeds": [{
            "title": title,
            "description": message[:4000],
            "color": 61695
        }]
    }
    async with session.post(DISCORD_WEBHOOK_URL, json=data) as resp:
        return f"Discord Broadcast Status: {resp.status}"

async def run_agency_swarm(total_bots: int = 111):
    print(f"=== CL40 WORLD AUTOMATION AGENCY :: INITIALIZING {total_bots} BOTS ===")
    
    # Step 1: Pull Live Tech & Social News
    news = fetch_live_news()
    news_block = "\n".join(news)
    print(f"[NEWS FEED]\n{news_block}\n")

    # Step 2: Ask Grok to synthesize a viral X (Twitter) + Discord + Stream briefing
    prompt = (
        f"Here are the latest live headlines:\n{news_block}\n\n"
        "Create: 1) A high-engagement X (Twitter) post for @chicoloco40, "
        "2) A Discord community alert, and 3) A live stream talking point."
    )
    ai_brief = generate_grok_intelligence(prompt)
    print(f"[GROK OUTPUT]\n{ai_brief}\n")

    # Step 3: Dispatch across n8n (which fans out to your 111 bots, X API, & socials) + Discord
    async with aiohttp.ClientSession() as session:
        tasks = [
            dispatch_to_discord(session, "CL40 Live AI & News Briefing", ai_brief),
            dispatch_to_n8n(session, 1, {
                "agency": "CL40 World",
                "active_bots": total_bots,
                "briefing": ai_brief,
                "sources": news
            })
        ]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        for res in results:
            print(f"[DISPATCH] {res}")

if __name__ == "__main__":
    asyncio.run(run_agency_swarm(total_bots=111))
