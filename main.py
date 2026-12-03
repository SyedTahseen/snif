
import requests
import json
import sys

BASE_URL = "https://usw.api.sniffies.com"

# TESTING ONLY: use a fresh session, not the credentials
# previously pasted into chat.
COOKIE = "access_token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiI2YjEwYjVlZDBmM2IyMzA4ODEyYmFhODkiLCJhY2NvdW50VHlwZSI6ImZyZWUiLCJwcml2YXRlIjoiMGQxMzJiODhhNjJlN2VlNjNlMDNkNDk1YTNjYTRiYTVhYWZiZThjNWZhYjFlYTFhYjg5NzQzZWUwZjVkOWFkYjRhMGEyMjUwMWQ2MDRhMGVhODJmY2I3NTc1NmY4M2Y4OWIzODNiMTVhZGVjZjUwMjlmZjhlOWZlNDNmNmUzMWMzOGM3OWVjMjI2MjBlNDIxNGI1MWIxNjMzODljN2E5MGQ3YzZkYzgwYjlkNzlhZTZmOGUyZmI3ZDYxMTJjNjQ5ODcyMDlhOTQyOTkwZjdkMWU2ZmQyZDg3MzU2NmZmNmE4YjRhYTAyNmZjYjc2NWY2MTI4OThlNjVlZmQ5YzM2NDUyMTM3ZjFkMmIzYmVhZjk4MWE4MDMzNWYxMDBlNDA0NDFmN2ZkYjhhMjhlN2FmY2Y0NjFhYjRlNDI5NGFhOTc2ZDM0ZmJhNjc2ZDVjMjBmYmNkZjNhZjMxNDM3OTU3ZGM1NDE3YmJlNjQ1MGJjMzgzMmEzZGExMjVhYzdjMDMzNzBkZjg3ZTY0NzZjYjYyZmQ3ZWZiZmYzY2JjMDk3YzYzZDRmNWI1ZDY5NTc2Njc5ZGFhYTY3MDM1ZmU0NTg1MzA3ZDliMmEwZDljNjNiMjZmODMyYjY0MTRlZmY2OTljZDM5MjlkMTQxMTJiNjJiOWRjZmVlYWI1MTljZTU5YzI2MmEyMzk2YWNkZGRiM2EyOWUxYmJiMmI0YTA2Y2ZkMDliNzkyZDg1ODA3MzZiOTQwYTM2NDcyNGMwOGU2MTMyOGEwYzc1MGFhODMyY2QyNDMzOThiNjdhYmQxNmYxYzQ1Mzc1MjRjMTYxYzVkMjE0ODRlZmIzODFkMDQ3MDhiOTUwYmY2MTZiYmI3ZDhlNmQ4ODFkYzZiYTZlMTI3NzVmIiwiaXBBZGRyZXNzIjoiMTUxLjI0MS4xOS4zNiIsInNlc3Npb25JZCI6ImQwYzRhNzIwLTNjMjQtNDk0Mi1iYjQ3LWRmOWU0MzVlYWQ3YiIsImRldmljZUlkIjoiY2JhZDBlMjctZTdhNi00ODllLTlmNjgtYjIyZGRlNzE2NWUyIiwiY2FwdGNoYSI6e30sIml2IjoiZjcwMjU4NTMxY2FlZjYzYmNlMDU1ODcyM2Q2ZTk2YzYiLCJqdXJpc2RpY3Rpb25Nb2RlIjoibnNmdyIsImlzSHVtYW4iOnRydWV9.n_PCSrx9lrGuWrxkCQUrLyO_vnSXt_NFyr7_nfMfrlA; session_id=d0c4a720-3c24-4942-bb47-df9e435ead7b"

HEADERS = {
    "User-Agent": "Dalvik/2.1.0 (Linux; U; Android 16)",
    "Accept": "application/json, text/plain, */*",
    "Content-Type": "application/json",
    "accept-language": "en-US,en;q=0.5",
    "ngsw-bypass": "true",
    "is-native": "android",
    "native-source": "android",
    "user-timezone": "Asia/Karachi",
    "Cookie": COOKIE,
}

# Put your exact /api/refresh JSON request body here.
# Use the payload from your own captured refresh request.
REFRESH_PAYLOAD = {
    # "your_original_refresh_field": "your_original_value"
}


def refresh_users(session):
    print("\nRefreshing nearby users...")

    response = session.post(
        BASE_URL + "/api/refresh",
        json=REFRESH_PAYLOAD,
        timeout=30
    )
    response.raise_for_status()

    data = response.json()

    visitors = (
        data.get("nearbyVisitors", {})
            .get("visitors", [])
    )

    if not visitors:
        print("No visitors found, or the response structure changed.")
        return []

    # Keep only records with an ID.
    users = [
        visitor for visitor in visitors
        if visitor.get("_id")
    ]

    return users


def show_users(users):
    print("\n========== NEARBY USERS ==========")

    for index, user in enumerate(users, start=1):
        user_id = user.get("_id")

        profile = (
            user.get("data", {})
                .get("profile", {})
        )

        name = (
            profile.get("name")
            or profile.get("displayName")
            or "Profile"
        )

        print(f"{index}. {name} | ID: {user_id}")

    print("==================================")


def send_message(session, user_id, message):
    payload = {
        "userIdTo": user_id,
        "global": False,
        "conversationId": None,
        "file": None,
        "body": message,
        "forcePhoneMessage": False
    }

    response = session.post(
        BASE_URL + "/api/conversation/new",
        json=payload,
        timeout=30
    )

    response.raise_for_status()
    return response.json()


def main():
    if "YOUR_FRESH_TOKEN" in COOKIE:
        sys.exit("Add your fresh session credentials first.")

    if not REFRESH_PAYLOAD:
        sys.exit(
            "Add your original /api/refresh JSON payload "
            "to REFRESH_PAYLOAD first."
        )

    session = requests.Session()
    session.headers.update(HEADERS)

    try:
        users = refresh_users(session)

        if not users:
            return

        show_users(users)

        choice = input(
            "\nEnter the number of the user to message "
            "(or 0 to exit): "
        ).strip()

        if not choice.isdigit():
            print("Invalid selection.")
            return

        number = int(choice)

        if number == 0:
            return

        if number < 1 or number > len(users):
            print("Selection is out of range.")
            return

        selected_user = users[number - 1]
        user_id = selected_user["_id"]

        message = input("\nEnter your message: ").strip()

        if not message:
            print("Message cannot be empty.")
            return

        print("\n========== MESSAGE PREVIEW ==========")
        print("Recipient ID:", user_id)
        print("Message:", message)
        print("=====================================")

        confirmation = input(
            'Type YES to send this message: '
        ).strip()

        if confirmation != "YES":
            print("Message cancelled.")
            return

        result = send_message(session, user_id, message)

        print("\nServer response:", result.get("message"))

        submitted = result.get("submittedMessage", {})
        if submitted:
            print("Message ID:", submitted.get("_id"))
            print("Conversation ID:", submitted.get("conversationId"))

    except requests.RequestException as error:
        print("Network/API error:", error)
    except ValueError:
        print("Could not parse the server response.")
    finally:
        session.close()


if __name__ == "__main__":
    main()
