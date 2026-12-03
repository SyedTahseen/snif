import requests
import json

url = "https://usw.api.sniffies.com/api/conversation/new"

payload = {
  "userIdTo": "6b0de99f2c30ef3a000d4adf",
  "global": False,
  "conversationId": None,
  "file": None,
  "body": "Hhiii",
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
  'Cookie': "access_token_set=true; regionCode=NH; id=6b10b5ed0f3b2308812baa89; authenticationTimestamp=2026-12-03T00:21:02.929Z; vanillaModeEnabled=true; stagingEnv=main; preprodEnv=main; anonId=e7a31014e2ef9fc677b20866; session_id=d0c4a720-3c24-4942-bb47-df9e435ead7b; __cf_bm=tYR5xhX6pUqoZSbI5tEgLL7PQGVug.X4voylV6v5Rxs-1796316136.9271233-1.0.1.1-7fIrXB0jTYu3IzcQ6VCKuxGFm_HWp8KogGgcJzC_7Wxjb.US8130NAuBG2WzVzHTnHrkxYdc0rTtft.0lwNZpPCM3Qu0MN7WEPbXPCyiWHjr4NOojEntHKqRMYpvrPWn; user-confirmed-age=true; _cfuvid=PgpXCiWlErHqstDZhQwn5rJlNIM0INJEdb6DOTv7ZrY-1796316142.7291474-1.0.1.1-uQcltXvg56GNp_REvMpu9OcKm7rUsxOYo_uzjrbCfHU; AWSALBTG=jFD271L/W1C/NpfQR5IrVtp/5K/SmXd2VNmuJXfVGF5TsHvL8Cv0b0Ugl5eDqxZ/GaAL4PNAxG0CHM1dA7rRoiCsHof9QC/Ceuv82YDffJ2kmxK+PuUV/ROdMAr25DgtZOTnuPXiEC9GR9ZRRRPCLi+NhO/zK7NwQAW2Ih/t29afsK/rtpk=; AWSALBTGCORS=jFD271L/W1C/NpfQR5IrVtp/5K/SmXd2VNmuJXfVGF5TsHvL8Cv0b0Ugl5eDqxZ/GaAL4PNAxG0CHM1dA7rRoiCsHof9QC/Ceuv82YDffJ2kmxK+PuUV/ROdMAr25DgtZOTnuPXiEC9GR9ZRRRPCLi+NhO/zK7NwQAW2Ih/t29afsK/rtpk=; access_token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiI2YjEwYjVlZDBmM2IyMzA4ODEyYmFhODkiLCJhY2NvdW50VHlwZSI6ImZyZWUiLCJwcml2YXRlIjoiZGM2NmJiMzZmY2YwZDg0M2IxMGQ1NGIxODYyZGMwZDRkZTZkNTU4NWY2YzQ4ZGM5NjY2OGExZWUzOTEzMTYyZDg5NTIzNzQ3ODllOGM5MmU3YjYyMjUyYThlZDNkM2RlYTM4MGNjZDZlNzBjMjFjOTEzYjMyMmY1N2M3YTgzNWJmNDY0NDI1YzEzNmMwNTVjY2E2NDE2NmIzNzRmYTVkNTRjZGQ1YTlmZWI4Mzk5YTY5YzVkODlhZDFkZTVlYjYwOGQ1OWRiYjdlZDAyMjg2YWE4ZTc0N2ZjMDQ1ZGM2ZmI1YWEyZmVjZWM0MzU3YmFlODg5ZDVhNTlmOGIwMWZhZDhjZGEzZjEyZmQ3MjVjNmMxZDNhZWYzYThjOTQyMTlkYjdiMTkwMzEyNWE5NDk0MDlkYzczZDI3NmZhM2QxMjg2ZDgyYzc4NDE0ZGI1YWFjMWMyYjM3NjI3ZTIzZjBmNmYxMWQ1MzNhZTUyOGNjMWNmNmQ4MWM3MDkyYzdhNDdiNGU1MTZhNGE3ZTQwMDVkMTgxNDVhOTU0NmY2MTkyMWFhODVjNjljYTY4NWEyYzRjN2Q3ZDAwYjBhOGE0Y2JmMmFlN2Y2MDIyOTZkMWJkODU4OTUzMjg0ZmZlNzA0YTg4ZmFlZDJiMTNlZDQwMzQzOGZkZmEwZDYxZDk2ODVjMGU3OGJmODExZTdlZTVmYTI2MzVkMjI5NmQwYzMzMjk2NGQzMDVlNzExMWRiYzhiZjI5Mzg2ODE1NmRkODc4ZTNmOGUxOTEzMjE0MzgxZTNjMmRmZjRhZjVhODg0YzVmYjk1YjM5NDdkYjkzYzVhNGU2NzQyNWI0NzFjY2I1NjQzZWVkOWY2M2M5NGQwYmVlZjQ2ZmNhOTI0ZTRlNjRlY2M5IiwiaXBBZGRyZXNzIjoiMzguMTU0LjE4NS45NyIsInNlc3Npb25JZCI6ImQwYzRhNzIwLTNjMjQtNDk0Mi1iYjQ3LWRmOWU0MzVlYWQ3YiIsImRldmljZUlkIjoiYjJiYTkxYjgtYTIwMC00OTA4LWI0NGQtZDgwZTliNmVhZTRiIiwiY2FwdGNoYSI6e30sIml2IjoiN2JjNTYyMzcyMDU4MzY2ZjQ2MmY4MDgwZWUyOGY0MzgiLCJqdXJpc2RpY3Rpb25Nb2RlIjoibnNmdyIsImlzSHVtYW4iOnRydWV9.WxcLldLB1dMUTrJ59lhK20Zg0PLlyvSymlj0dVc3jyE"
}

response = requests.post(url, data=json.dumps(payload), headers=headers)

print(response.text)