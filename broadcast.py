"""
Sniffies Broadcast Script
==========================
Fetches online nearby users from the Sniffies API (via main.py logic),
then asks you for a message and sends it to each online user one by one
with randomized delays to avoid Cloudflare detection.

REQUIRES:
  pip install curl_cffi

USAGE:
  python broadcast.py
"""

import json
import time
import random
from datetime import datetime, timezone
from curl_cffi import requests as cf_requests
from config import CONFIG


# ─────────────────────────────────────────────
#  HELPERS
# ─────────────────────────────────────────────

def build_payload(cfg: dict) -> dict:
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"
    return {
        "timeThreshold": now,
        "physicalLocation":  {"lat": cfg["lat"], "lng": cfg["lng"]},
        "virtualLocation":   {"lat": cfg["lat"], "lng": cfg["lng"]},
        "placeRadius": cfg["place_radius"],
        "currentConversationUserIds": [],
        "otherConversationUserIds": [],
        "filters": {
            "BASIC_FILTERS": {
                "GUYS_WITH_PHOTOS": cfg["filter_guys_with_photos"],
                "CONNECTED_NOW":    cfg["filter_connected_now"],
            }
        },
        "privateExtendedProfile": {
            "stats": {
                "age":        cfg["profile"].get("age"),
                "heightInCm": cfg["profile"].get("heightInCm"),
                "weightInKg": None,
                "endowment":  {"lengthInCm": None, "isCut": None},
                "body":       None,
            },
            "sexuality": {
                "gender":     cfg["profile"].get("gender", "man"),
                "spectrum":   None,
                "attitude":   None,
                "expression": [],
            },
            "identity":  {"gender": None, "ethnicity": None},
            "scene": {
                "hosting": [], "public": [], "attraction": [],
                "fetishes": [], "kinks": [], "action": [], "interaction": [],
            },
            "health": {
                "protection": None, "hivStatus": None,
                "immunizations": [], "drugAbuse": [], "carrying": [],
            },
        },
        "chatDataTimeThreshold": 1796313895491,
    }


def build_headers(cookie: str) -> dict:
    """Headers that closely match a real Android OkHttp request."""
    return {
        "User-Agent":        "Dalvik/2.1.0 (Linux; U; Android 16; CPH2691 Build/UKQ1.231108.001)",
        "Accept":            "application/json, text/plain, */*",
        "Accept-Encoding":   "gzip, deflate, br",
        "Accept-Language":   "en-US,en;q=0.9",
        "Content-Type":      "application/json",
        "Connection":        "Keep-Alive",
        "ngsw-bypass":       "true",
        "is-native":         "android",
        "native-source":     "android",
        "user-timezone":     "Asia/Karachi",
        "Cookie":            cookie,
    }


def fmt_distance(miles: float | None) -> str:
    if miles is None:
        return "? mi"
    return f"{miles:.2f} mi"


def human_delay(base: float = 8.0, jitter: float = 6.0):
    """Sleep for base ± jitter seconds to mimic human timing."""
    delay = base + random.uniform(-jitter, jitter)
    delay = max(3.0, delay)  # never less than 3s
    time.sleep(delay)


# ─────────────────────────────────────────────
#  FETCH ONLINE USERS
# ─────────────────────────────────────────────

def fetch_online_users(cfg: dict) -> list[dict]:
    """Call the refresh endpoint and return only online (broadcasting) visitors."""
    payload = build_payload(cfg)
    headers = build_headers(cfg["cookie"])

    print(f"📡 Fetching nearby users at ({cfg['lat']:.4f}, {cfg['lng']:.4f}) …")

    # curl_cffi impersonates Android's OkHttp TLS fingerprint
    resp = cf_requests.post(
        "https://uswapi2.sniffies.com/api/refresh",
        data=json.dumps(payload),
        headers=headers,
        impersonate="chrome110",  # closest TLS fingerprint to OkHttp
        timeout=15,
    )

    if resp.status_code != 200:
        print(f"❌ HTTP {resp.status_code}: {resp.text[:300]}")
        return []

    body = resp.json()
    visitors = body.get("nearbyVisitors", {}).get("visitors", [])
    online = [v for v in visitors if v.get("data", {}).get("isBroadcasting", False)]
    return online


# ─────────────────────────────────────────────
#  SEND MESSAGE
# ─────────────────────────────────────────────

def send_message(user_id: str, message: str, cookie: str) -> bool:
    """Send a message to a single user. Returns True on success."""
    url = "https://uswapi2.sniffies.com/api/conversation/new"

    payload = {
        "userIdTo": user_id,
        "global": False,
        "conversationId": None,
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
                    print(f"\n     ⚠  Rate limited after {max_retries} attempts. Giving up.")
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
    print("  Sniffies Broadcast")
    print("=" * 60)

    online_users = fetch_online_users(CONFIG)

    if not online_users:
        print("\n😶 No online users found. Nothing to broadcast.")
        return

    max_u = CONFIG["max_users"]
    targets = online_users[:max_u] if max_u else online_users

    print(f"\n🟢 {len(targets)} online user(s) found:\n")
    print(f"  {'#':>3}  {'Distance':10}  {'ID'}")
    print("  " + "─" * 45)
    for i, v in enumerate(targets, 1):
        uid  = v.get("_id", "?")
        dist = fmt_distance(v.get("distance"))
        name = (v.get("data", {}).get("profile", {}).get("displayName") or "").strip()
        label = f"{name}  " if name else ""
        print(f"  {i:>3}  {dist:10}  {label}{uid}")

    print()
    message = input("✏️  Enter your broadcast message: ").strip()

    if not message:
        print("❌ Empty message. Aborting.")
        return

    print(f"\n📨 About to send to {len(targets)} user(s):")
    print(f'   "{message}"')
    confirm = input("\nSend? (y/N): ").strip().lower()
    if confirm != "y":
        print("Aborted.")
        return

    print()
    success = 0
    fail    = 0
    for i, v in enumerate(targets, 1):
        uid  = v.get("_id", "?")
        dist = fmt_distance(v.get("distance"))
        print(f"  [{i}/{len(targets)}] Sending to {uid}  ({dist}) … ", end="", flush=True)

        ok = send_message(uid, message, CONFIG["cookie"])
        if ok:
            print("✅ sent")
            success += 1
        else:
            print("❌ failed")
            fail += 1

        if i < len(targets):
            human_delay(base=8.0, jitter=5.0)  # ~3–13s random delay

    print(f"\n{'─'*60}")
    print(f"✅ Sent: {success}  ❌ Failed: {fail}  Total: {len(targets)}")
    print("Done. ✓")


if __name__ == "__main__":
    main()
