import os
from dotenv import load_dotenv
from google import genai
#from lastfm import get_recent_tracks
#from app import user


load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def get_vibes(tracks):

    track_lines = []
    for track in tracks:
        title = track.get("name", "Unknown track")
        artist_info = track.get("artist", {})
        artist = artist_info.get("#text", "Unknown artist")
        track_lines.append(f"{title} -{artist}")


    prompt = (
        "Here are someone's recent songs:\n" + "\n".join(track_lines) +
        "\n\nGive 10 concrete imagery words (like rain, moon, road, fire) "
        "that capture the vibe and would appear in poems. "
        'Reply only as JSON: {"vibe": "one sentence", "words": ["a","b","c","d","e","f","g","h","i","j"]}'
    )

    resp = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt,
    )
    return resp.text

