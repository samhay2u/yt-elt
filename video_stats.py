import json

import requests

import os
from dotenv import load_dotenv

load_dotenv(dotenv_path="./.env")   # read secrets from .env
API_KEY = os.getenv("API_KEY")      # use API_KEY wherever the old key was

CHANNEL_HANDLE="MrBeast"

url = f"https://youtube.googleapis.com/youtube/v3/channels?part=contentDetails&forHandle={CHANNEL_HANDLE}&key={API_KEY}"
response = requests.get(url)

print(response.json())


data = response.json()
print(json.dumps(data, indent=4))
channel_items = data['items'][0]
channel_playlistId = channel_items['contentDetails']['relatedPlaylists']['uploads']
print(channel_playlistId)
