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
    for model in ["gemini-3.5-flash", "gemini-3.6-flash", "gemini-3.5-flash-lite"]: #loop that tries diff gemini api's in case one doesn't work
        for attempt in range(2): #two "attempt"s for each model
            try: # try to run the prompt per attempt
                resp = client.models.generate_content(
                    model=model,
                    contents=prompt,
                )
                return resp.text #if yes, return the prompt response 
            except errors.ServerError: #if tries don't work, and it's a server error
                time.sleep(2)  # overloaded, wait briefly before a second attempt 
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
