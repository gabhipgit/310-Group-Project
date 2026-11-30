import os
import requests
from dotenv import load_dotenv

load_dotenv()
key = os.getenv("LASTFM_API_KEY")



def get_recent_tracks(user, limit=10):
    r = requests.get("https://ws.audioscrobbler.com/2.0/", params={
    "method": "user.getrecenttracks",
    "user": user,
    "api_key": key,
    "format": "json",
    "limit": limit,
    })
    #print(r.status_code)
    #print(r.json())
    return r.status_code, r.json()
