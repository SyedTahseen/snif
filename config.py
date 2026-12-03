"""
Shared configuration for Sniffies scripts.
Edit this file only — main.py and broadcast.py both import from here.
"""

CONFIG = {
    # Your location (latitude, longitude)
    "lat": 33.85990439779022,
    "lng": -118.23832110241392,

    # Search radius in miles
    "place_radius": "11.7",

    # Your profile stats
    "profile": {
        "age": 22,
        "heightInCm": 175,
        "gender": "man",
    },

    # Filters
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
        # ← replace with your current access_token
        "access_token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiI2YjEwYjVlZDBmM2IyMzA4ODEyYmFhODkiLCJhY2NvdW50VHlwZSI6ImZyZWUiLCJwcml2YXRlIjoiNTM1YWMyNDA2NmVjZjhjMWM3YjI4ZTUwNjk2NDFkN2Q3ZmEzMjQxMjA2OTEyNDg2NzJiNDc4MzU3NjZmMDQxNjA0ZjdhN2QxZGY2ZGM2ZDNhZWE3MjliZDExMmM1Y2VlNGY3YWU0MjM5M2JkZDBjN2E3NDJlMmJhODMyZTUzMTI0MGVjNTEwMmJjOWVkZDk3YjI0MmZlMWEwMzZiZDg5MmMzZTM0MTM4Y2M3MWMzMzBlNThmMjVhOWUyMDRkMmM1Y2VjOWZkOTM4YzVmZGJmZDQ4Yzc1M2E0NDQ4MDA3NzU4OGQxMmEyZjJhMWE0ZWI0MzQ4MGM0MzI2NjVhM2U5NzA1YTcyYzIxN2VkYjgwMTBmMjNmODRmYTU5OGVmYzI5NjRlNmQ4MGRjZDU0OWYwYWEyNjYwNDE1NjhlYWRkM2U0ZGE4MDY2ZjhkNGRkMDZhY2RlYTBiODljNmMwMjIwOTVhYjhlZDA5NjY0ZTk3MzhiMTU0NGUwY2Q0ZWVhZTE3ZDM3NmEyNmJmYjQ5NDhmNGI0YzAzZjdiMjM3MDIxMGExZWExNzkzMzE1YTQwNjZjYzI5MTViYjczNmQ5MTUwMzUwZmE2OWQ4MGU3YzQ5OWVhYWVmNWFhYmE2NTk2YWY5MzAyM2IzZWY3MDE0NWVhOTg0MWUwZTdiYmFlMmFjMDdjYTYwZTI4MjM4MzY5YWNjMDBiNWEyYzVjYjQ1OWZiOTZhM2VlNTk4Y2EyZjQwNjA0ZDk4OTQwMzJkZDkyYjMyOTQ1YjY2OWFlMjQyYzRmYjQ1ZmNlMmM5NmJhY2JlYTkwM2U0MzdiNWZiYzM3MDE2OTQxNzdlNTY5NmMyMWFkZGVkNjRkZjIyN2FhYzkwZmM0YWVjZjc5NzM4NjZiOTlhIiwiaXBBZGRyZXNzIjoiMTUxLjI0MS4xOS4zNiIsInNlc3Npb25JZCI6ImQwYzRhNzIwLTNjMjQtNDk0Mi1iYjQ3LWRmOWU0MzVlYWQ3YiIsImRldmljZUlkIjoiY2JhZDBlMjctZTdhNi00ODllLTlmNjgtYjIyZGRlNzE2NWUyIiwiY2FwdGNoYSI6e30sIml2IjoiYWUwMzAwMDczOWRjNmViZmMyNDViYmE4NTQ2ODY0OTYiLCJqdXJpc2RpY3Rpb25Nb2RlIjoibnNmdyIsImlzSHVtYW4iOnRydWV9.KW4UUVMaYJ1QDytpEU9C3EW9uKhFSHpGQIxmNG3WOaA"
    ),

    # Display options (used by main.py)
    "show_blurb": True,
    "show_health": False,
    "show_coords": False,
    "show_scene": True,
    "show_home": True,
    "show_last_seen": True,
    "max_users": 0,  # 0 = show/send to all
}
