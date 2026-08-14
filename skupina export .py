import asyncio
import csv
import os
from telethon import TelegramClient
from telethon.errors import FloodWaitError, RPCError

# ============================================================
# TELEGRAM API CREDENTIALS
# Získaj ich na https://my.telegram.org
# ============================================================

API_ID = 36702648
API_HASH = "8c71f5e86adc02340b5c2557f76258e1"

# Zdrojová skupina:
# napr. "@source_group"
SOURCE_GROUP = "https://t.me/AirdropDetectiveTeam"

# Súbor s exportovanými členmi
OUTPUT_FILE = "members.csv"

# ============================================================


async def export_members():
    client = TelegramClient("member_export_session", API_ID, API_HASH)

    await client.start()

    print(f"[+] Connected to Telegram")
    print(f"[+] Reading members from: {SOURCE_GROUP}")

    try:
        entity = await client.get_entity(SOURCE_GROUP)

        count = 0

        with open(
            OUTPUT_FILE,
            "w",
            newline="",
            encoding="utf-8"
        ) as csvfile:

            writer = csv.writer(csvfile)

            writer.writerow([
                "user_id",
                "username",
                "first_name",
                "last_name",
                "phone",
                "is_bot",
                "is_deleted"
            ])

            async for user in client.iter_participants(entity):

                # Preskoči deleted accounts
                if user.deleted:
                    continue

                # Preskoči botov
                if user.bot:
                    continue

                username = user.username or ""
                first_name = user.first_name or ""
                last_name = user.last_name or ""

                # Telefón je často nedostupný kvôli privacy nastaveniam
                phone = user.phone or ""

                writer.writerow([
                    user.id,
                    username,
                    first_name,
                    last_name,
                    phone,
                    user.bot,
                    user.deleted
                ])

                count += 1

                if count % 100 == 0:
                    print(f"[+] Exported: {count}")

        print()
        print("=" * 50)
        print(f"[+] Finished")
        print(f"[+] Members exported: {count}")
        print(f"[+] Output: {OUTPUT_FILE}")
        print("=" * 50)

    except FloodWaitError as e:
        print(f"[!] Telegram requested a cooldown: {e.seconds} seconds")

    except RPCError as e:
        print(f"[!] Telegram API error: {e}")

    except Exception as e:
        print(f"[!] Error: {e}")

    finally:
        await client.disconnect()


if __name__ == "__main__":
    asyncio.run(export_members())