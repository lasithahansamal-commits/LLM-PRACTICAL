from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = [
    "https://www.googleapis.com/auth/calendar.readonly"
]

flow = InstalledAppFlow.from_client_secrets_file(
    "credentials.json", SCOPES
)

creds = flow.run_local_server(port=0)

service = build("calendar", "v3", credentials=creds)

calendar = service.calendars().get(
    calendarId="primary"
).execute()

print("Google Calendar connected successfully!")