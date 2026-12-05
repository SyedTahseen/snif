"""
Sniffies Reply Script
======================
Fetches your existing conversations then sends a follow-up
message to each one that has received a reply from the other person.

Flow:
  1. Call /api/conversations/more (paginated) to get all conversations
  2. Filter to conversations where the other person has replied
     (i.e. the last message author is NOT your own user ID)
  3. Send the reply message to each, using conversationId so it
     threads into the existing chat rather than opening a new one

REQUIRES:
  pip install curl_cffi

USAGE:
  python reply.py
"""

import json
import time
import random
from datetime import datetime, timezone
from curl_cffi import requests as cf_requests
from config import CONFIG

MY_USER_ID = "6b10b5ed0f3b2308812baa89"  # your account id from the cookie id= field


# ─────────────────────────────────────────────
#  HELPERS
# ─────────────────────────────────────────────

def build_headers(cookie: str) -> dict:
    return {
        "User-Agent":       "Dalvik/2.1.0 (Linux; U; Android 16; CPH2691 Build/UKQ1.231108.001)",
        "Accept":           "application/json, text/plain, */*",
        "Accept-Encoding":  "gzip, deflate, br",
        "Accept-Language":  "en-US,en;q=0.9",
        "Content-Type":     "application/json",
        "Connection":       "Keep-Alive",
        "ngsw-bypass":      "true",
        "is-native":        "android",
        "native-source":    "android",
        "user-timezone":    "Asia/Karachi",
        "Cookie":           cookie,
    }


def human_delay(base: float = 6.0, jitter: float = 4.0):
    delay = base + random.uniform(-jitter, jitter)
    delay = max(2.0, delay)
    time.sleep(delay)


# ─────────────────────────────────────────────
#  FETCH ALL CONVERSATIONS (paginated)
# ─────────────────────────────────────────────

def fetch_all_conversations(cookie: str) -> list[dict]:
    """
    Calls /api/conversations/more repeatedly, walking backwards
    through time until no more conversations are returned.
    """
    url = "https://uswapi2.sniffies.com/api/conversations/more"
    headers = build_headers(cookie)
    all_convos = []
    # Start with a future timestamp so we get the most recent first
    earliest_ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"

    print("📥 Fetching conversations…")
    page = 1
    while True:
        payload = {"earliestLoadedConversationTimestamp": earliest_ts}
        try:
            resp = cf_requests.post(
                url,
                data=json.dumps(payload),
                headers=headers,
                impersonate="chrome110",
                timeout=15,
            )
        except Exception as e:
            print(f"  ⚠  Request error on page {page}: {e}")
            break

        if resp.status_code != 200:
            print(f"  ⚠  HTTP {resp.status_code} on page {page}: {resp.text[:200]}")
            break

        body = resp.json()
        convos = body.get("conversations", [])
        if not convos:
            break

        all_convos.extend(convos)
        print(f"  Page {page}: {len(convos)} conversations (total so far: {len(all_convos)})")

        # The next page uses the createdAt of the oldest conversation on this page
        oldest = convos[-1]
        earliest_ts = oldest.get("createdAt", earliest_ts)
        page += 1

        if len(convos) < 25:  # server returns 25 per page; fewer means last page
            break

        time.sleep(1)

    print(f"✅ Total conversations fetched: {len(all_convos)}\n")
    return all_convos


# ─────────────────────────────────────────────
#  FILTER: conversations with replies
# ─────────────────────────────────────────────

def filter_replied(convos: list[dict]) -> list[dict]:
    """
    Keep conversations where:
    - The last message was sent by the OTHER person (they replied)
    - The conversation is not deleted by the other party
    - Not flagged as spam / denied
    """
    replied = []
    for c in convos:
        last_msg = c.get("lastSentMessage")
        if not last_msg:
            continue
        author = last_msg.get("author", "")
        if author == MY_USER_ID:
            continue  # last message is mine, they haven't replied yet
        if c.get("isSpam") or c.get("isDenied"):
            continue
        # Skip if other party deleted the conversation
        deleted_markers = c.get("deletedConversationMarker", [])
        partner_deleted = any(
            m.get("user", "") != MY_USER_ID for m in deleted_markers
        )
        if partner_deleted:
            continue
        replied.append(c)
    return replied


# ─────────────────────────────────────────────
#  SEND REPLY into existing conversation
# ─────────────────────────────────────────────

def send_reply(conversation_id: str, partner_id: str, message: str, cookie: str) -> bool:
    """Send a message into an existing conversation thread."""
    url = "https://uswapi2.sniffies.com/api/conversation/new"

    payload = {
        "userIdTo": partner_id,
        "global": False,
        "conversationId": conversation_id,   # <-- key difference from broadcast
        "file": None,
        "body": message,
        "forcePhoneMessage": False,
    }

    headers = build_headers(cookie)
    wait = 30
    max_retries = 5

    for attempt in range(1, max_retries + 1):
        try:
            response = cf_requests.post(
                url,
                data=json.dumps(payload),
                headers=headers,
                impersonate="chrome110",
                timeout=15,
            )
            if response.status_code in (200, 201):
                return True
            elif response.status_code == 429:
                if attempt < max_retries:
                    print(f"\n     ⏳ Rate limited. Waiting {wait}s (retry {attempt}/{max_retries - 1})… ", end="", flush=True)
                    time.sleep(wait)
                    wait *= 2
                else:
                    print(f"\n     ⚠  Rate limited after {max_retries} attempts.")
                    return False
            else:
                print(f"\n     ⚠  HTTP {response.status_code}: {response.text[:200]}")
                return False
        except Exception as e:
            print(f"\n     ⚠  Request error: {e}")
            return False

    return False


# ─────────────────────────────────────────────
#  MAIN
# ─────────────────────────────────────────────

def main():
    print("=" * 60)
    print("  Sniffies Reply Script")
    print("=" * 60 + "\n")

    cookie = CONFIG["cookie"]

    # 1. Fetch all conversations
    all_convos = fetch_all_conversations(cookie)
    if not all_convos:
        print("😶 No conversations found.")
        return

    # 2. Filter to those with replies from the other person
    replied = filter_replied(all_convos)

    if not replied:
        print("😶 No conversations with replies found.")
        return

    print(f"💬 {len(replied)} conversation(s) have replies from the other person:\n")
    print(f"  {'#':>3}  {'Conversation ID':28}  {'Partner ID':28}  {'Last message'}")
    print("  " + "─" * 95)
    for i, c in enumerate(replied, 1):
        cid = c["_id"]
        last_msg = c.get("lastSentMessage", {})
        author = last_msg.get("author", "?")
        body = (last_msg.get("body") or "[media]")[:30]
        # Find partner (the participant who is not us)
        partner = next(
            (p for p in c.get("participants", []) if p != MY_USER_ID),
            "?"
        )
        print(f"  {i:>3}  {cid:28}  {partner:28}  \"{body}\"")

    # 3. Ask for the reply message
    print()
    message = input("✏️  Enter your reply message: ").strip()
    if not message:
        print("❌ Empty message. Aborting.")
        return

    print(f"\n📨 About to reply to {len(replied)} conversation(s):")
    print(f'   "{message}"')
    confirm = input("\nSend? (y/N): ").strip().lower()
    if confirm != "y":
        print("Aborted.")
        return

    # 4. Send replies
    print()
    success = 0
    fail = 0
    for i, c in enumerate(replied, 1):
        cid = c["_id"]
        partner = next(
            (p for p in c.get("participants", []) if p != MY_USER_ID),
            "?"
        )
        print(f"  [{i}/{len(replied)}] Replying to conv {cid} (partner: {partner}) … ", end="", flush=True)

        ok = send_reply(cid, partner, message, cookie)
        if ok:
            print("✅ sent")
            success += 1
        else:
            print("❌ failed")
            fail += 1

        if i < len(replied):
            human_delay(base=6.0, jitter=4.0)

    print(f"\n{'─'*60}")
    print(f"✅ Sent: {success}  ❌ Failed: {fail}  Total: {len(replied)}")
    print("Done. ✓")


if __name__ == "__main__":
    main()
