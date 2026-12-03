"""
Sniffies Nearby Users Script
=============================
Fetches and lists nearby users from the Sniffies API.

USAGE:
  python sniffies_users.py

CONFIGURATION:
  Edit the CONFIG section below before running.

API ENDPOINT: POST https://usw.api.sniffies.com/api/refresh
"""

import requests
import json
from datetime import datetime, timezone


# ─────────────────────────────────────────────
#  CONFIGURATION  — edit these before running
# ─────────────────────────────────────────────

CONFIG = {
    # Your location (latitude, longitude)
    "lat": 33.85990439779022,
    "lng": -118.23832110241392,

    # Search radius in miles (placeRadius)
    "place_radius": "11.7",

    # Your profile stats (sent with every refresh)
    "profile": {
        "age": 22,
        "heightInCm": 175,
        "gender": "man",
    },

    # Filters: set False to disable
    "filter_guys_with_photos": True,
    "filter_connected_now": True,

    # ── Authentication ──────────────────────────
    # Paste your full Cookie header string here:
    "cookie": (
        "access_token_set=true; regionCode=NH; "
        "id=6b10b5ed0f3b2308812baa89; "
        "authenticationTimestamp=2026-12-03T00:21:02.929Z; "
        "vanillaModeEnabled=true; stagingEnv=main; preprodEnv=main; "
        "user-confirmed-age=true; "
        "session_id=d0c4a720-3c24-4942-bb47-df9e435ead7b; "
        # ← replace the access_token below with your current one
        "access_token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiI2YjEwYjVlZDBmM2IyMzA4ODEyYmFhODkiLCJhY2NvdW50VHlwZSI6ImZyZWUiLCJwcml2YXRlIjoiNTM1YWMyNDA2NmVjZjhjMWM3YjI4ZTUwNjk2NDFkN2Q3ZmEzMjQxMjA2OTEyNDg2NzJiNDc4MzU3NjZmMDQxNjA0ZjdhN2QxZGY2ZGM2ZDNhZWE3MjliZDExMmM1Y2VlNGY3YWU0MjM5M2JkZDBjN2E3NDJlMmJhODMyZTUzMTI0MGVjNTEwMmJjOWVkZDk3YjI0MmZlMWEwMzZiZDg5MmMzZTM0MTM4Y2M3MWMzMzBlNThmMjVhOWUyMDRkMmM1Y2VjOWZkOTM4YzVmZGJmZDQ4Yzc1M2E0NDQ4MDA3NzU4OGQxMmEyZjJhMWE0ZWI0MzQ4MGM0MzI2NjVhM2U5NzA1YTcyYzIxN2VkYjgwMTBmMjNmODRmYTU5OGVmYzI5NjRlNmQ4MGRjZDU0OWYwYWEyNjYwNDE1NjhlYWRkM2U0ZGE4MDY2ZjhkNGRkMDZhY2RlYTBiODljNmMwMjIwOTVhYjhlZDA5NjY0ZTk3MzhiMTU0NGUwY2Q0ZWVhZTE3ZDM3NmEyNmJmYjQ5NDhmNGI0YzAzZjdiMjM3MDIxMGExZWExNzkzMzE1YTQwNjZjYzI5MTViYjczNmQ5MTUwMzUwZmE2OWQ4MGU3YzQ5OWVhYWVmNWFhYmE2NTk2YWY5MzAyM2IzZWY3MDE0NWVhOTg0MWUwZTdiYmFlMmFjMDdjYTYwZTI4MjM4MzY5YWNjMDBiNWEyYzVjYjQ1OWZiOTZhM2VlNTk4Y2EyZjQwNjA0ZDk4OTQwMzJkZDkyYjMyOTQ1YjY2OWFlMjQyYzRmYjQ1ZmNlMmM5NmJhY2JlYTkwM2U0MzdiNWZiYzM3MDE2OTQxNzdlNTY5NmMyMWFkZGVkNjRkZjIyN2FhYzkwZmM0YWVjZjc5NzM4NjZiOTlhIiwiaXBBZGRyZXNzIjoiMTUxLjI0MS4xOS4zNiIsInNlc3Npb25JZCI6ImQwYzRhNzIwLTNjMjQtNDk0Mi1iYjQ3LWRmOWU0MzVlYWQ3YiIsImRldmljZUlkIjoiY2JhZDBlMjctZTdhNi00ODllLTlmNjgtYjIyZGRlNzE2NWUyIiwiY2FwdGNoYSI6e30sIml2IjoiYWUwMzAwMDczOWRjNmViZmMyNDViYmE4NTQ2ODY0OTYiLCJqdXJpc2RpY3Rpb25Nb2RlIjoibnNmdyIsImlzSHVtYW4iOnRydWV9.KW4UUVMaYJ1QDytpEU9C3EW9uKhFSHpGQIxmNG3WOaA"
    ),

    # Display options
    "show_blurb": True,       # show profile blurb/bio
    "show_health": False,     # show HIV/protection info
    "show_coords": False,     # show lat/lng of each user
    "show_scene": True,       # show scene/kink preferences
    "show_home": True,        # show home city and home distance
    "show_last_seen": True,   # show last active / online status
    "max_users": 0,           # 0 = show all; set e.g. 25 to cap
}


# ─────────────────────────────────────────────
#  HELPERS
# ─────────────────────────────────────────────

IMAGE_BASE = "https://sniffies-media.imgix.net/"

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
        "User-Agent":       "Dalvik/2.1.0 (Linux; U; Android 16; CPH2691 Build/UKQ1.231108.001)",
        "Accept":           "application/json, text/plain, */*",
        "Accept-Encoding":  "gzip",
        "Content-Type":     "application/json",
        "accept-language":  "en-US,en;q=0.5",
        "ngsw-bypass":      "true",
        "is-native":        "android",
        "native-source":    "android",
        "user-timezone":    "Asia/Karachi",
        "Cookie":           cookie,
    }


def fmt_distance(miles: float | None) -> str:
    if miles is None:
        return "? mi"
    return f"{miles:.2f} mi"


def fmt_stats(stats: dict) -> str:
    parts = []
    if stats.get("age"):
        parts.append(f"Age {stats['age']}")
    if stats.get("heightInCm"):
        parts.append(f"{stats['heightInCm']} cm")
    if stats.get("weightInKg"):
        parts.append(f"{stats['weightInKg']} kg")
    if stats.get("body"):
        parts.append(stats["body"])
    end = stats.get("endowment", {})
    if end and end.get("lengthInCm"):
        cut = "cut" if end.get("isCut") else "uncut"
        parts.append(f"{end['lengthInCm']} cm {cut}")
    return " · ".join(parts) if parts else "—"


def fmt_sexuality(sx: dict) -> str:
    parts = []
    for key in ("gender", "spectrum", "attitude"):
        v = sx.get(key)
        if v:
            parts.append(v)
    expr = sx.get("expression") or []
    if expr:
        parts.append(", ".join(expr))
    return " / ".join(parts) if parts else "—"


def fmt_health(h: dict) -> str:
    parts = []
    if h.get("hivStatus"):
        parts.append(f"HIV: {h['hivStatus']}")
    if h.get("protection"):
        parts.append(f"Protection: {h['protection']}")
    imm = h.get("immunizations") or []
    if imm:
        parts.append(f"Immunized: {', '.join(imm)}")
    return " · ".join(parts) if parts else "—"


def fmt_scene(scene: dict) -> str:
    """Format scene/kink preferences into a readable string."""
    lines = []
    labels = {
        "hosting":    "Hosting",
        "public":     "Public",
        "attraction": "Into",
        "fetishes":   "Fetishes",
        "kinks":      "Kinks",
        "action":     "Action",
        "interaction":"Interaction",
    }
    for key, label in labels.items():
        vals = scene.get(key) or []
        if vals:
            lines.append(f"{label}: {', '.join(vals)}")
    return "  |  ".join(lines) if lines else "—"


def fmt_last_seen(data: dict) -> str:
    """Return a human-readable online/last-seen string."""
    from datetime import datetime, timezone, timedelta
    is_broadcasting = data.get("isBroadcasting", False)
    connect_time    = data.get("connectUpdateTime")
    disconnect_time = data.get("disconnectTime")

    now = datetime.now(timezone.utc)

    def _ago(ts: str) -> str:
        try:
            t = datetime.fromisoformat(ts.replace("Z", "+00:00"))
            diff = now - t
            secs = int(diff.total_seconds())
            if secs < 60:
                return f"{secs}s ago"
            elif secs < 3600:
                return f"{secs // 60}m ago"
            elif secs < 86400:
                return f"{secs // 3600}h ago"
            else:
                return f"{secs // 86400}d ago"
        except Exception:
            return ts or "?"

    if is_broadcasting:
        seen = _ago(connect_time) if connect_time else "now"
        return f"🟢 Online  (active {seen})"
    else:
        seen = _ago(disconnect_time) if disconnect_time else "?"
        return f"⚫ Offline (last seen {seen})"


def primary_photo_url(images: list) -> str | None:
    for img in images:
        path = img.get("path", "")
        if path and path not in ("EMPTY_PRIMARY",):
            return IMAGE_BASE + path
    return None


def print_user(idx: int, visitor: dict, cfg: dict):
    uid      = visitor.get("_id", "?")
    distance = visitor.get("distance")
    data     = visitor.get("data", {})
    profile  = data.get("profile", {})
    ext      = profile.get("extended", {})
    loc      = visitor.get("location", {})
    acct     = data.get("accountType", "?")
    hosting  = profile.get("hostingStatus", {})
    images   = profile.get("images", [])

    stats    = ext.get("stats", {})
    sx       = ext.get("sexuality", {})
    health   = ext.get("health", {})
    scene    = ext.get("scene", {})
    blurb    = profile.get("blurb") or ""

    # Home location
    home_loc  = data.get("homeLocation", {}) or {}
    home_city = home_loc.get("city")
    home_admin = home_loc.get("admin_name")
    home_dist = data.get("homeDistanceInMiles")

    # Hosting badge
    h_type = hosting.get("hostingType") if hosting else None
    hosting_map = {"S": "🏠 Hosting", "C": "🚗 Car", "GH": "👁 Glory Hole",
                   "LP": "📍 Location", "T": "✈ Travel"}
    hosting_str = hosting_map.get(h_type, "") if h_type else ""

    # Account type badge
    acct_badge = {"paid": "⭐", "promoted": "🔷", "free": "", "anonymous": "👤"}.get(acct, "")

    # Suspended flag
    suspended_str = "  ⛔ SUSPENDED" if data.get("isSuspended") else ""

    # Photo
    photo = primary_photo_url(images)
    photo_str = f"  📸 {photo}" if photo else "  📸 No photo"

    sep = "─" * 60
    print(f"\n{sep}")
    print(f"#{idx:>3}  {acct_badge} [{acct}]  {hosting_str}{suspended_str}")
    print(f"  ID       : {uid}")
    print(f"  Distance : {fmt_distance(distance)}")
    if cfg.get("show_last_seen"):
        print(f"  Status   : {fmt_last_seen(data)}")
    print(f"  Stats    : {fmt_stats(stats)}")
    print(f"  Sexuality: {fmt_sexuality(sx)}")
    if cfg.get("show_home"):
        if home_city:
            city_str = f"{home_city}, {home_admin}" if home_admin else home_city
            dist_str = f"  ({home_dist:.1f} mi from home)" if home_dist else ""
            print(f"  Home     : {city_str}{dist_str}")
    if cfg.get("show_scene") and scene:
        scene_str = fmt_scene(scene)
        if scene_str != "—":
            # wrap long scene info across lines
            if len(scene_str) > 80:
                parts = scene_str.split("  |  ")
                print(f"  Scene    : {parts[0]}")
                for part in parts[1:]:
                    print(f"             {part}")
            else:
                print(f"  Scene    : {scene_str}")
    if cfg.get("show_health"):
        print(f"  Health   : {fmt_health(health)}")
    if cfg.get("show_coords") and loc:
        print(f"  Location : lat={loc.get('lat')}, lon={loc.get('lon')}")
    if cfg.get("show_blurb") and blurb.strip():
        short = blurb.strip().replace("\n", " ")
        if len(short) > 120:
            short = short[:117] + "…"
        print(f"  Bio      : {short}")
    print(photo_str)


# ─────────────────────────────────────────────
#  MAIN
# ─────────────────────────────────────────────

def main():
    print("=" * 60)
    print("  Sniffies Nearby Users")
    print("=" * 60)

    if "YOUR_ACCESS_TOKEN_HERE" in CONFIG["cookie"]:
        print("\n⚠  WARNING: Replace YOUR_ACCESS_TOKEN_HERE in the cookie"
              " field inside CONFIG before running.\n")

    payload = build_payload(CONFIG)
    headers = build_headers(CONFIG["cookie"])

    print(f"\n📡 Requesting nearby users at ({CONFIG['lat']:.4f}, {CONFIG['lng']:.4f}) …\n")

    try:
        resp = requests.post(
            "https://usw.api.sniffies.com/api/refresh",
            data=json.dumps(payload),
            headers=headers,
            timeout=15,
        )
    except requests.RequestException as e:
        print(f"❌ Request failed: {e}")
        return

    if resp.status_code != 200:
        print(f"❌ HTTP {resp.status_code}: {resp.text[:300]}")
        return

    try:
        body = resp.json()
    except ValueError:
        print("❌ Could not parse JSON response.")
        print(resp.text[:500])
        return

    # Save updated token from response header
    new_token = resp.cookies.get("access_token")
    if new_token:
        print(f"🔑 New access_token received (save it for next run):\n{new_token[:60]}…\n")

    nearby = body.get("nearbyVisitors", {})
    visitors = nearby.get("visitors", [])
    total = len(visitors)

    if not visitors:
        print("😶 No nearby visitors found (try adjusting filters or location).")
        return

    max_u = CONFIG["max_users"]
    display = visitors[:max_u] if max_u else visitors

    print(f"✅ Found {total} nearby user(s)  (showing {len(display)})\n")

    # Summary table first
    print(f"{'#':>4}  {'St':2}  {'Account':10}  {'Distance':10}  {'Age':>5}  {'Attitude':18}  {'Home City':20}  {'ID'}")
    print("─" * 95)
    for i, v in enumerate(display, 1):
        d  = v.get("data", {})
        pr = d.get("profile", {})
        ex = pr.get("extended", {})
        st = ex.get("stats", {})
        sx = ex.get("sexuality", {})
        online = "🟢" if d.get("isBroadcasting") else "⚫"
        home_loc = d.get("homeLocation") or {}
        home_city = home_loc.get("city") or "?"
        print(
            f"{i:>4}  "
            f"{online:2}  "
            f"{d.get('accountType','?'):10}  "
            f"{fmt_distance(v.get('distance')):10}  "
            f"{str(st.get('age','?')):>5}  "
            f"{str(sx.get('attitude','?')):18}  "
            f"{home_city:20}  "
            f"{v.get('_id','?')}"
        )

    print("\n" + "=" * 60)
    print("  DETAILED PROFILES")
    print("=" * 60)

    for i, v in enumerate(display, 1):
        print_user(i, v, CONFIG)

    print(f"\n{'─'*60}")
    print(f"Total shown: {len(display)} / {total}")
    print("Done. ✓")


if __name__ == "__main__":
    main()
