from flask import Flask, render_template, request # request (Flask), not requests!
from lastfm import get_recent_tracks
from gemini import get_vibes, add_to_vibes
import json


app = Flask(__name__)
@app.route("/")
def home():
    return render_template("home.html")

@app.route("/data", methods=["GET", "POST"])
def data():
    user = None #NOT NEEDED DELETE LATER
    
    # 1. Read the search term from the form
    user = request.args.get("username", "").strip()
    # 2. Empty input? → home page + message (check BEFORE calling the API)
    if user == "":
        return render_template("home.html", message="Enter a username.")
    # 3. Checks if the user exists and API works
    else:
        status_code, response = get_recent_tracks(user) #where lastfm api is called
        print(status_code, response)
        if not isinstance(response, dict) or "error" in response:
            return render_template("home.html", message="User not found")
        if status_code != 200:
            return render_template("home.html", message="API Error- Tracks Not Found")
        else:
    # 4. retrieves their recent tracks: where tracks data is extracted from the API response
            tracks = response.get("recenttracks", {}).get("track", []) #within the json (dictionaries), takes the track list (not just the track's fields that we use)
   
    # 5. No results, or nothing useful to show? → home page + message
            if isinstance(tracks, dict):
                tracks = [tracks]
            if len(tracks) == 0: #Change this to < 10 later
                return render_template("data.html", message="Not enough data: Listen to more music first")
    # 6. Otherwise → results page where users see their recent tracks
            # vibes = json.loads(get_vibes(tracks))
            raw = get_vibes(tracks) #ai debug code recommended
            vibes = json.loads(raw) if raw else None #ai debug code recommended
        if vibes: #Ai debug
            add_to_vibes(vibes) #ai debug
            # raw = get_vibes(tracks) TEST CODE
            # print(repr(raw)) TEST CODE
            # vibes = json.loads(raw) TEST CODE
            #add_to_vibes(vibes)
            return render_template("data.html", tracks=tracks, user=user, vibes=vibes)
