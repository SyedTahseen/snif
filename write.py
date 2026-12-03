import requests
import json

url = "https://uswapi2.sniffies.com/api/conversation/new"

payload = {
  "userIdTo": "64c7722b5e7754f553b1f601",
  "global": False,
  "conversationId": None,
  "file": None,
  "body": "Hru?",
  "forcePhoneMessage": False
}

headers = {
  'User-Agent': "Dalvik/2.1.0 (Linux; U; Android 16; CPH2691 Build/UKQ1.231108.001)",
  'Accept': "application/json, text/plain, */*",
  'Accept-Encoding': "gzip",
  'Content-Type': "application/json",
  'accept-language': "en-US,en;q=0.5",
  'ngsw-bypass': "true",
  'is-native': "android",
  'native-source': "android",
  'user-timezone': "Asia/Karachi",
  'Cookie': "access_token_set=true; regionCode=NH; id=6b10b5ed0f3b2308812baa89; authenticationTimestamp=2026-12-03T00:21:02.929Z; vanillaModeEnabled=true; stagingEnv=main; preprodEnv=main; session_id=d0c4a720-3c24-4942-bb47-df9e435ead7b; anonId=abc0c9cb7451e38d9513fc3d; _cfuvid=SHpV5D8fFsSfjsW65gG5rsxeBVrUQjZ8sPcr2KH1SnA-1796317830.585111-1.0.1.1-LbbTywRbl4ZjUb574RZ6NvRBHUT3kNxrmDc4O8XODdw; __cf_bm=o1LKuCi1_J3w_1JywB7w9og5efwP6qR9jhgKsTKHBQI-1796319816.170022-1.0.1.1-hDI5cM2u2gtKKK4AUfZnrtfabts1k.jA.4CTtd3DuucP4..fG7nPEHI3M4B25YqEkbuOnXssEPEcCePah2xMcUBHfwfkjwicQJ2rYQZpdJFkyZgrzHbEvsQvFGS0iibE; AWSALBTG=gTmf3MTMe45IKbc/d0i6Vl+LX0QlFBR4A5t8UYgCxS1v5ZjC+b1TRcNAuyQ9jU6rBYIMz1EFekoE4p/357tt47JWgpHmrBnGXlejHDuF6gUxtByPm3x85nNtNWLVpDq5/Kpubx+iGFc+2rruUK4IdOZ5Qvtnteoon7Uf+/qpPhX0NPrYtFE=; AWSALBTGCORS=gTmf3MTMe45IKbc/d0i6Vl+LX0QlFBR4A5t8UYgCxS1v5ZjC+b1TRcNAuyQ9jU6rBYIMz1EFekoE4p/357tt47JWgpHmrBnGXlejHDuF6gUxtByPm3x85nNtNWLVpDq5/Kpubx+iGFc+2rruUK4IdOZ5Qvtnteoon7Uf+/qpPhX0NPrYtFE=; access_token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiI2YjEwYjVlZDBmM2IyMzA4ODEyYmFhODkiLCJhY2NvdW50VHlwZSI6ImZyZWUiLCJwcml2YXRlIjoiYzFhZTY1YzFjMmYxMzY1ZjJjZTJlNTA4YTBiZTc0ZGVlYzYzYjVjYTAwNTBjZTM3YTM5ODVjZDY1MGNhNTRmMDUzYjE2OTUzOWM4ZWRjODBjZmE3ZmVmYjIwYjkxY2Y4ZDBlM2NhMjFiMGFmYzZkM2VjMjgzNTczZWIzYjYzMDNmMWU3OTI1MmI2ODVhYzhjZDM1MDJhMGNjMzlkYmRmNGI5YzRmNzEzYzU0M2UwMmMwMzVkNjVmMDVkYzhmMDU4NWMzNmM1MTBiOTBiNzVjMjQ2ZTdlNjNlM2U1NzFiNTFjOWE5MTU5YWVhNjc3ZTcxMWNkNmI4MzU5OTQ3ZThiNDY1YmU0OWNiNzk4OWQxNWU1ZTZlNjM4M2Y1NGJiZTc1ZGQyMzc4Njc5MzU4YzAzN2EwMTBlMTkwNDI2OWUxMzQyYzU5ZGJhZGYyYTFiZjhjZTQxNWI5MDIyZTg3NzI0NWJkMDkxOWRmNThhMTlhODgzZTMzYzViN2UwZWIxYThjNWJiMjViZWExYjgxNWUzNzQ3MWI4ZTFlMmUyNTcyNjliMGI4YTAxZTc3OTNjNzUyYTQwMDNjNWFhZmYxZGFkZTIzZjE3YWQ3YjU2ZWQzMjI5NjRlMGNkZGVhNDVjZTNjNWM4YjkxMWViOTk4YzViOTc0MDg0ZDZlMDg4OTMxMmMzYmQ3ZjRiYWJkZjBmNTViNjEzNWZhNzQ2ZDI3YmFkOGJmNjBiODhmZDkzNmU2MGI2OTY2MDc1MDExZjhjNTdhYTZjOGM1ZGMwMzBjMGIxOTM3NmI5Zjc4ZDc3OGI5ZTY2MjYzNzkyOTk0OGNhM2Q5N2EzMWUzNDcxMmQ2NGNlYmVhNWRmNDI3ZjhkMzlmNGNlZGUyNDBiYjFlN2MxNDFkIiwiaXBBZGRyZXNzIjoiMTUxLjI0MS4xOS4zNiIsInNlc3Npb25JZCI6ImQwYzRhNzIwLTNjMjQtNDk0Mi1iYjQ3LWRmOWU0MzVlYWQ3YiIsImRldmljZUlkIjoiZjcwOWYzMGUtY2U2Mi00MGI4LWJlNjgtYTA5NmYzMTFlOWI3IiwiY2FwdGNoYSI6e30sIml2IjoiODdiZTQzNjdjMjg3MDgyYmJiMDcwMGExMDFhNTcwMjkiLCJqdXJpc2RpY3Rpb25Nb2RlIjoibnNmdyIsImlzSHVtYW4iOnRydWV9.fGyrQdn1lEz_thW3_B1K2xAVBUj6U6R1jyuoMRgXZ88"
}

response = requests.post(url, data=json.dumps(payload), headers=headers)

print(response.text)