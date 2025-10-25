from telethon import TelegramClient
import asyncio
import json
import os



api_id = use_your_api_id_here
api_hash = "use_your_api_hash_here"



channels = ["@Animeforever8", "@bkk9a"]  # public channels
output_file = "messages.jsonl"
seen_ids = set()  # deduplication

async def main():
    client = TelegramClient("session", api_id, api_hash)
    await client.start()

    total_collected = 0
    for channel in channels:
        print(f"Collecting from {channel}...")
        try:
            async for message in client.iter_messages(channel, limit=200):
                if message.id in seen_ids:
                    continue
                seen_ids.add(message.id)

                record = {
                    "id": message.id,
                    "channel": channel,
                    "date": str(message.date),
                    "text": message.text or ""
                }

                with open(output_file, "a", encoding="utf-8") as f:
                    f.write(json.dumps(record, ensure_ascii=False) + "\n")

                total_collected += 1

        except Exception as e:
            print(f"Error with {channel}: {e}")
            await asyncio.sleep(5)  # basic retry/backoff

    print(f"\n✅ Done! Collected {total_collected} messages total.")

asyncio.run(main())