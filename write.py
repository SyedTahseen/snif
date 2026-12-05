"""
Sniffies Write Script
======================
Sends a single message to one specific user.

REQUIRES:
  pip install curl_cffi

USAGE:
  python write.py
"""

import json
from curl_cffi import requests as cf_requests
from config import CONFIG

url = "https://uswapi2.sniffies.com/api/conversation/new"

payload = {
    "userIdTo": "662b4ea929a8b9a45c77f630",
    "global": False,
    "conversationId": None,
    "file": None,
    "body": "Hi",
    "forcePhoneMessage": False,
}

headers = {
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
    "Cookie":           CONFIG["cookie"],
}

response = cf_requests.post(
    url,
    data=json.dumps(payload),
    headers=headers,
    impersonate="chrome110",
    timeout=15,
)

print(response.text)
