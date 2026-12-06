# AI-ASSISTED: Used AI to help structure the POST confirmation/regeneration routing in /data,
# parse submitted JSON/comma-separated vibe words, and integrate PoetryDB poem lookup and error states.

import json
from flask import Flask, render_template, request  # request (Flask), not requests!
from lastfm import get_recent_tracks
from gemini import (
    get_vibes,
    regenerate_vibes,
    parse_vibe_response,
    add_to_vibes,
)
from poetry import fetch_poems_for_words

app = Flask(__name__)


def _extract_tracks(response):
    if not isinstance(response, dict):
        return []
    tracks = response.get("recenttracks", {}).get("track", [])
    if isinstance(tracks, dict):
        tracks = [tracks]
    return tracks if isinstance(tracks, list) else []


def _parse_words_list(raw_words):
    if not raw_words:
        return []
    try:
        parsed = json.loads(raw_words)
        if isinstance(parsed, list):
            return [str(w).strip() for w in parsed if str(w).strip()]
    except (ValueError, TypeError):
        pass
    return [w.strip() for w in str(raw_words).split(",") if w.strip()]


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/data", methods=["GET", "POST"])
def data():
    if request.method == "POST":
        user = (request.form.get("username") or "").strip()
        action = (request.form.get("action") or "confirm").strip()
    else:
        user = (request.args.get("username") or "").strip()
        action = (request.args.get("action") or "initial").strip()

    # 1. Empty input? -> home page + message (check BEFORE calling the API)
    if user == "":
        return render_template("home.html", message="Enter a username.")

    # 2. Check if the user exists and Last.fm API works
    status_code, response = get_recent_tracks(user)
    if not isinstance(response, dict) or "error" in response:
        return render_template("home.html", message="User not found")
    if status_code != 200:
        return render_template("home.html", message="API Error- Tracks Not Found")

    # 3. Extract recent tracks
    tracks = _extract_tracks(response)
    if len(tracks) < 10:
        return render_template(
            "data.html",
            tracks=[],
            user=user,
            vibe_data=None,
            poems=[],
            poem_error=None,
            confirmed=False,
            message="Not enough data: Listen to more music first",
        )

    poems = []
    poem_error = None
    confirmed = False
    vibe_data = None

    # 4. Handle user confirmation ("No" -> new vibe words, "Yes" -> fetch poems)
    if request.method == "POST" and action == "regen":
        prev_words = _parse_words_list(request.form.get("prev_words"))
        regenerated = regenerate_vibes(tracks, previous_words=prev_words)
        if regenerated and regenerated.get("words"):
            vibe_data = regenerated
            add_to_vibes(vibe_data)
        else:
            vibe_data = {"vibe": "", "words": prev_words}
            poem_error = (
                "Could not generate a new set of vibe words right now. "
                "Please try again or confirm the current words."
            )

    elif request.method == "POST" and action == "confirm":
        words = _parse_words_list(request.form.get("confirmed_words"))
        vibe_summary = (request.form.get("vibe_summary") or "").strip()
        vibe_data = {"vibe": vibe_summary, "words": words}
        confirmed = True
        if words:
            add_to_vibes(vibe_data)
        result = fetch_poems_for_words(words, max_poems=5)
        poems = result["poems"]
        poem_error = result["error"]

    else:
        raw = get_vibes(tracks)
        parsed = parse_vibe_response(raw)
        if parsed and parsed.get("words"):
            vibe_data = parsed
            add_to_vibes(vibe_data)
        else:
            vibe_data = {"vibe": "", "words": []}
            poem_error = "Could not generate vibe words at the moment. Please try again."

    return render_template(
        "data.html",
        tracks=tracks,
        user=user,
        vibe_data=vibe_data,
        poems=poems,
        poem_error=poem_error,
        confirmed=confirmed,
    )