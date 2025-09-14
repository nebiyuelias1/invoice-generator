import requests
from requests.auth import HTTPBasicAuth
import os

TOGGL_API_TOKEN = 'replace_with_your_token'  # Replace with your actual Toggl API token or set as an environment variable

def get_logs():
    url = "https://api.track.toggl.com/api/v9/me/time_entries"
    response = requests.get(url, auth=HTTPBasicAuth(TOGGL_API_TOKEN, "api_token"))
    response.raise_for_status()
    return response.json()


