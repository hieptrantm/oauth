from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = ['https://www.googleapis.com/auth/calendar']

flow = InstalledAppFlow.from_client_secrets_file(
    'credentials.json', SCOPES)

creds = flow.run_local_server(port=0)

service = build('calendar', 'v3', credentials=creds)

# Get calendar IDs
calendar_list = service.calendarList().list().execute()

print("Your calendars:")
for calendar in calendar_list["items"]:
    print(calendar["summary"], "->", calendar["id"])

print("\nUpcoming events:\n")

events_result = service.events().list(
    calendarId='primary',
    maxResults=10,
    singleEvents=True,
    orderBy='startTime'
).execute()

events = events_result.get('items', [])

for event in events:
    start = event['start'].get('dateTime', event['start'].get('date'))
    print(start, event['summary'])


event_json = {
    "summary": "AI Meeting",
    "location": "Online",
    "description": "Discuss deep learning project",
    "start": {
        "dateTime": "2026-03-20T10:00:00+07:00",
        "timeZone": "Asia/Ho_Chi_Minh"
    },
    "end": {
        "dateTime": "2026-03-20T11:00:00+07:00",
        "timeZone": "Asia/Ho_Chi_Minh"
    }
}

event = service.events().insert(
    calendarId="primary",
    body=event_json
).execute()

print("Event created:")
print(event["htmlLink"])
