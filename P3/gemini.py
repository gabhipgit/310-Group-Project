# AI-ASSISTED: Used AI to implement parse_vibe_response() 
# and regenerate_vibes() (prompting Gemini to avoid previously rejected vibe words with model fallback retries).

# lesson.py: list of vibes, saved in lesson.json.
# The pattern for saved data: load -> change -> save.
import json
from pathlib import Path

#Claud debugging recommendations
import time
from google.genai import errors

FILE = Path(__file__).with_name("vibes.json")
import os
from dotenv import load_dotenv
from google import genai



load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# Tried in order: your current model first, then fallbacks: AI Debug 
MODELS = ["gemini-3.5-flash", "gemini-3.6-flash", "gemini-3.5-flash-lite"] 
#MODELS = ["gemini-3.5-flash", "gemini-3.5-flash-lite"]
CACHE_FILE = Path(__file__).with_name("gemini_cache.json")  # separate from vibes.json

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


    #AI Generated 
    # code to find gemini api that will work and not bug out 
    #for model in ["gemini-3.5-flash","gemini-3.5-flash-lite"]:
    for model in ["gemini-3.5-flash", "gemini-3.6-flash", "gemini-3.5-flash-lite"]: #loop that tries diff gemini api's in case one doesn't work ALSO PUT THIS BSCK LTER
        for attempt in range(2): #two "attempt"s for each model
            try: # try to run the prompt per attempt
                resp = client.models.generate_content(
                    model=model,
                    contents=prompt,
                )
                return resp.text #if yes, return the prompt response 
            except errors.ServerError: #if tries don't work, and it's a server error
                time.sleep(2)  # overloaded, wait briefly before a second attempt 
            except errors.ClientError as e:
                if e.code == 429:
                    break
                raise
    return None  # every model was overloaded


def load_vibes():
    """Return the saved vibes, or an empty list if nothing is saved yet."""
    try:
        with open(FILE, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def save_vibes(vibes):
    """Write the whole word list back to the file."""
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(vibes, f, indent=2)

#AI-WRITTEN
def add_to_vibes(vibe):
    """Save new words and return False if any word was already present."""
    saved_words = load_vibes() #load the existing vibes from the file
    seen_words = {word.casefold() for word in saved_words}
    found_duplicate = False

    for word in vibe["words"]: # gets the vibe words from the vibe section of resp.text
        word = word.strip()
        normalized_word = word.casefold()
        if normalized_word in seen_words: #check if the word is already present
            found_duplicate = True 
        else:
            saved_words.append(word) #change the list of saved words by adding the new word
            seen_words.add(normalized_word) #adds the new word to the set of seen words

    save_vibes(saved_words) # save the updated vibes back to the file
    return not found_duplicate

#AI-GENERATED 
SAVED_POEMS_FILE = Path(__file__).with_name("saved_poems.json")


def add_to_saved_poems(vibe_words, poems): #takes in the generated vibe words, and poems data
    """Save each new vibe word with its matching poem details."""
    try: #checks if save_poems already exists
        with open(SAVED_POEMS_FILE, encoding="utf-8") as f:
            saved_records = json.load(f) #load existing records
    except FileNotFoundError:
        saved_records = [] #if not, empty list

    seen_words = {record["word"].casefold() for record in saved_records} #gets vibes and poems already seen
    added_record = False

    for raw_word in vibe_words: #checks if word has already been listed
        word = str(raw_word).strip()
        normalized_word = word.casefold()
        if not word or normalized_word in seen_words:
            continue #if word is not empty and hasn't been seen before, go on

        matching_poems = [
            {
                "title": poem["title"],
                "author": poem["author"],
                "lines": poem["lines"],
            }
            for poem in poems
            if str(poem.get("matched_word", "")).strip().casefold() == normalized_word
        ]
        if not matching_poems:
            continue

        saved_records.append({"word": word, "poems": matching_poems}) #change by adding the new vibes and poems
        seen_words.add(normalized_word)
        added_record = True

    with open(SAVED_POEMS_FILE, "w", encoding="utf-8") as f:
        json.dump(saved_records, f, indent=2) #saves the results by turning the python into json

    return added_record


import re


def parse_vibe_response(raw):
    """Parse Gemini text/dict output into {'vibe': str, 'words': list[str]}."""
    if raw is None:
        return None
    if isinstance(raw, dict):
        parsed = raw
    else:
        text = str(raw).strip()
        if not text:
            return None

        # Strip ```json ... ``` wrappers if Gemini includes markdown fences
        fenced = re.search(r"```(?:json)?\s*(.*?)\s*```", text, flags=re.DOTALL | re.IGNORECASE)
        if fenced:
            text = fenced.group(1).strip()

        try:
            parsed = json.loads(text)
        except json.JSONDecodeError:
            return None

    if not isinstance(parsed, dict):
        return None

    raw_words = parsed.get("words", [])
    if not isinstance(raw_words, list):
        raw_words = []

    cleaned_words = []
    seen = set()
    for item in raw_words:
        word = str(item).strip()
        if word and word.casefold() not in seen:
            seen.add(word.casefold())
            cleaned_words.append(word)

    return {
        "vibe": str(parsed.get("vibe", "")).strip(),
        "words": cleaned_words[:10],
    }


def regenerate_vibes(tracks, previous_words=None):
    """Generate a new set of vibe words when the user dislikes/declines the current vibe words.

    Avoids reusing previous_words so the user gets fresh imagery words after choosing No.
    """
    previous_words = previous_words or []
    prev_set = {str(w).strip().casefold() for w in previous_words if str(w).strip()}

    track_lines = []
    for track in tracks:
        title = track.get("name", "Unknown track")
        artist_info = track.get("artist", {})
        artist = (
            artist_info.get("#text", "Unknown artist")
            if isinstance(artist_info, dict)
            else str(artist_info)
        )
        track_lines.append(f"{title} - {artist}")

    avoid_note = ""
    if previous_words:
        avoid_note = (
            "The user did not like these previous vibe words, so do NOT reuse them: "
            + ", ".join(str(w) for w in previous_words)
            + ".\n"
        )

    prompt = (
        "Here are someone's recent songs:\n"
        + "\n".join(track_lines)
        + "\n\n"
        + avoid_note
        + "Give 10 concrete imagery words (like rain, moon, road, fire) "
        "that capture a fresh vibe and would appear in poems.\n"
        'Reply only as JSON: {"vibe": "one sentence", "words": '
        '["a","b","c","d","e","f","g","h","i","j"]}'
    )

    # Uses the same fallback model list and retry loop as get_vibes
    for model in MODELS:
        for _ in range(2):
            try:
                resp = client.models.generate_content(
                    model=model,
                    contents=prompt,
                )
                parsed = parse_vibe_response(getattr(resp, "text", None))
                if parsed and parsed.get("words"):
                    filtered = [w for w in parsed["words"] if w.casefold() not in prev_set]
                    if filtered:
                        parsed["words"] = filtered[:10]
                    return parsed
            except errors.ServerError:
                time.sleep(2)
    return None
