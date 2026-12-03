"""
Sniffies Broadcast Script
==========================
Fetches online nearby users from the Sniffies API (via main.py logic),
then asks you for a message and sends it to each online user one by one
with a 1-second delay between sends.

USAGE:
  python broadcast.py

CONFIGURATION:
  Edit the CONFIG section (same as main.py).
"""

import requests
import json
import time
from datetime import datetime, timezone


# ─────────────────────────────────────────────
#  CONFIGURATION  — keep in sync with main.py
# ─────────────────────────────────────────────

CONFIG = {
    "lat": 33.85990439779022,
    "lng": -118.23832110241392,
    "place_radius": "11.7",
    "profile": {
        "age": 22,
        "heightInCm": 175,
        "gender": "man",
    },
    "filter_guys_with_photos": True,
    "filter_connected_now": True,

    # ── Authentication ──────────────────────────
    "cookie": (
        "access_token_set=true; regionCode=NH; "
        "id=6b10b5ed0f3b2308812baa89; "
        "authenticationTimestamp=2026-12-03T00:21:02.929Z; "
        "vanillaModeEnabled=true; stagingEnv=main; preprodEnv=main; "
        "user-confirmed-age=true; "
        "session_id=d0c4a720-3c24-4942-bb47-df9e435ead7b; "
        "access_token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiI2YjEwYjVlZDBmM2IyMzA4ODEyYmFhODkiLCJhY2NvdW50VHlwZSI6ImZyZWUiLCJwcml2YXRlIjoiNTM1YWMyNDA2NmVjZjhjMWM3YjI4ZTUwNjk2NDFkN2Q3ZmEzMjQxMjA2OTEyNDg2NzJiNDc4MzU3NjZmMDQxNjA0ZjdhN2QxZGY2ZGM2ZDNhZWE3MjliZDExMmM1Y2VlNGY3YWU0MjM5M2JkZDBjN2E3NDJlMmJhODMyZTUzMTI0MGVjNTEwMmJjOWVkZDk3YjI0MmZlMWEwMzZiZDg5MmMzZTM0MTM4Y2M3MWMzMzBlNThmMjVhOWUyMDRkMmM1Y2VjOWZkOTM4YzVmZGJmZDQ4Yzc1M2E0NDQ4MDA3NzU4OGQxMmEyZjJhMWE0ZWI0MzQ4MGM0MzI2NjVhM2U5NzA1YTcyYzIxN2VkYjgwMTBmMjNmODRmYTU5OGVmYzI5NjRlNmQ4MGRjZDU0OWYwYWEyNjYwNDE1NjhlYWRkM2U0ZGE4MDY2ZjhkNGRkMDZhY2RlYTBiODljNmMwMjIwOTVhYjhlZDA5NjY0ZTk3MzhiMTU0NGUwY2Q0ZWVhZTE3ZDM3NmEyNmJmYjQ5NDhmNGI0YzAzZjdiMjM3MDIxMGExZWExNzkzMzE1YTQwNjZjYzI5MTViYjczNmQ5MTUwMzUwZmE2OWQ4MGU3YzQ5OWVhYWVmNWFhYmE2NTk2YWY5MzAyM2IzZWY3MDE0NWVhOTg0MWUwZTdiYmFlMmFjMDdjYTYwZTI4MjM4MzY5YWNjMDBiNWEyYzVjYjQ1OWZiOTZhM2VlNTk4Y2EyZjQwNjA0ZDk4OTQwMzJkZDkyYjMyOTQ1YjY2OWFlMjQyYzRmYjQ1ZmNlMmM5NmJhY2JlYTkwM2U0MzdiNWZiYzM3MDE2OTQxNzdlNTY5NmMyMWFkZGVkNjRkZjIyN2FhYzkwZmM0YWVjZjc5NzM4NjZiOTlhIiwiaXBBZGRyZXNzIjoiMTUxLjI0MS4xOS4zNiIsInNlc3Npb25JZCI6ImQwYzRhNzIwLTNjMjQtNDk0Mi1iYjQ3LWRmOWU0MzVlYWQ3YiIsImRldmljZUlkIjoiY2JhZDBlMjctZTdhNi00ODllLTlmNjgtYjIyZGRlNzE2NWUyIiwiY2FwdGNoYSI6e30sIml2IjoiYWUwMzAwMDczOWRjNmViZmMyNDViYmE4NTQ2ODY0OTYiLCJqdXJpc2RpY3Rpb25Nb2RlIjoibnNmdyIsImlzSHVtYW4iOnRydWV9.KW4UUVMaYJ1QDytpEU9C3EW9uKhFSHpGQIxmNG3WOaA"
    ),

    "max_users": 0,  # 0 = all online users
}


# ─────────────────────────────────────────────
#  HELPERS (from main.py)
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
    return {
        "User-Agent":      "Dalvik/2.1.0 (Linux; U; Android 16; CPH2691 Build/UKQ1.231108.001)",
        "Accept":          "application/json, text/plain, */*",
        "Accept-Encoding": "gzip",
        "Content-Type":    "application/json",
        "accept-language": "en-US,en;q=0.5",
        "ngsw-bypass":     "true",
        "is-native":       "android",
        "native-source":   "android",
        "user-timezone":   "Asia/Karachi",
        "Cookie":          cookie,
    }


def fmt_distance(miles: float | None) -> str:
    if miles is None:
        return "? mi"
    return f"{miles:.2f} mi"


# ─────────────────────────────────────────────
#  FETCH ONLINE USERS
# ─────────────────────────────────────────────

def fetch_online_users(cfg: dict) -> list[dict]:
    """Call the refresh endpoint and return only online (broadcasting) visitors."""
    payload = build_payload(cfg)
    headers = build_headers(cfg["cookie"])

    print(f"📡 Fetching nearby users at ({cfg['lat']:.4f}, {cfg['lng']:.4f}) …")
    resp = requests.post(
        "https://usw.api.sniffies.com/api/refresh",
        data=json.dumps(payload),
        headers=headers,
        timeout=15,
    )

    if resp.status_code != 200:
        print(f"❌ HTTP {resp.status_code}: {resp.text[:300]}")
        return []

    body = resp.json()
    visitors = body.get("nearbyVisitors", {}).get("visitors", [])

    # Filter to online only (isBroadcasting == True)
    online = [v for v in visitors if v.get("data", {}).get("isBroadcasting", False)]
    return online


# ─────────────────────────────────────────────
#  SEND MESSAGE (from write.py)
# ─────────────────────────────────────────────

def send_message(user_id: str, message: str, cookie: str) -> bool:
    """Send a message to a single user. Returns True on success."""
    url = "https://usw.api.sniffies.com/api/conversation/new"

    payload = {
        "userIdTo": user_id,
        "global": False,
        "conversationId": None,
        "file": None,
        "body": message,
        "forcePhoneMessage": False,
    }

    headers = build_headers(cookie)

    try:
        response = requests.post(
            url,
            data=json.dumps(payload),
            headers=headers,
            timeout=15,
        )
        if response.status_code in (200, 201):
            return True
        else:
            print(f"     ⚠  HTTP {response.status_code}: {response.text[:200]}")
            return False
    except requests.RequestException as e:
        print(f"     ⚠  Request error: {e}")
        return False


# ─────────────────────────────────────────────
#  MAIN
# ─────────────────────────────────────────────

def main():
    print("=" * 60)
    print("  Sniffies Broadcast")
    print("=" * 60)

    # 1. Fetch online users
    online_users = fetch_online_users(CONFIG)

    if not online_users:
        print("\n😶 No online users found. Nothing to broadcast.")
        return

    max_u = CONFIG["max_users"]
    targets = online_users[:max_u] if max_u else online_users

    # 2. Show who will receive the message
    print(f"\n🟢 {len(targets)} online user(s) found:\n")
    print(f"  {'#':>3}  {'Distance':10}  {'ID'}")
    print("  " + "─" * 45)
    for i, v in enumerate(targets, 1):
        uid  = v.get("_id", "?")
        dist = fmt_distance(v.get("distance"))
        name = (v.get("data", {}).get("profile", {}).get("displayName") or "").strip()
        label = f"{name}  " if name else ""
        print(f"  {i:>3}  {dist:10}  {label}{uid}")

    # 3. Ask for the broadcast message
    print()
    message = input("✏️  Enter your broadcast message: ").strip()

    if not message:
        print("❌ Empty message. Aborting.")
        return

    # 4. Confirm before sending
    print(f"\n📨 About to send to {len(targets)} user(s):")
    print(f'   "{message}"')
    confirm = input("\nSend? (y/N): ").strip().lower()
    if confirm != "y":
        print("Aborted.")
        return

    # 5. Send one by one with 1-second delay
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

        if i < len(targets):          # no delay after the last one
            time.sleep(1)

    # 6. Summary
    print(f"\n{'─'*60}")
    print(f"✅ Sent: {success}  ❌ Failed: {fail}  Total: {len(targets)}")
    print("Done. ✓")


if __name__ == "__main__":
    main()
