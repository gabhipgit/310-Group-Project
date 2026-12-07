# AI-ASSISTED: Used AI to write fetch_poems_for_words() for querying the PoetryDB /lines/<word> endpoint,
# and handling 404/non-200 HTTP errors cleanly.
import json
from pathlib import Path

import requests

POETRYDB_BASE = "https://poetrydb.org"
SAVED_POEMS_FILE = Path(__file__).with_name("saved_poems.json")


def fetch_poems_for_words(words, max_poems=5, timeout=8):
    """Use saved poems first, then search PoetryDB for uncached vibe words.

    Returns a dict:
      {
        "poems": [...],          # list of poem dicts (up to max_poems)
        "matched_words": [...],  # words that returned at least one poem
        "error": None or str     # human-readable message when no poems or API error
      }
    """
    if not words:
        return {
            "poems": [],
            "matched_words": [],
            "error": "No vibe words available to search for poems.",
        }

    try:
        with open(SAVED_POEMS_FILE, encoding="utf-8") as f:
            saved_records = json.load(f)
    except FileNotFoundError:
        saved_records = []

    if not isinstance(saved_records, list):
        raise ValueError("saved_poems.json must contain a list of saved poem records.")

    cached_poems_by_word = {}
    for record in saved_records:
        if not isinstance(record, dict):
            raise ValueError("Each saved poem record must be an object.")
        saved_word = record.get("word")
        saved_poems = record.get("poems")
        if not isinstance(saved_word, str) or not isinstance(saved_poems, list):
            raise ValueError("Each saved poem record must have a word and a poems list.")
        normalized_word = saved_word.strip().casefold()
        if normalized_word:
            cached_poems_by_word.setdefault(normalized_word, saved_poems)

    poems = []
    matched_words = []
    seen_titles = set()
    had_http_error = False
    last_status = None

    for raw_word in words:
        if len(poems) >= max_poems:
            break

        word = str(raw_word).strip()
        if not word:
            continue

        cached_poems = cached_poems_by_word.get(word.casefold())
        if cached_poems:
            word_added = False
            for item in cached_poems:
                if not isinstance(item, dict):
                    continue
                title = str(item.get("title") or "Untitled")
                author = str(item.get("author") or "Unknown")
                lines = item.get("lines", [])
                if not isinstance(lines, list) or not lines:
                    continue

                key = (title.casefold(), author.casefold())
                if key in seen_titles:
                    continue

                seen_titles.add(key)
                poems.append({
                    "title": title,
                    "author": author,
                    "lines": lines,
                    "matched_word": word,
                })
                word_added = True
                if len(poems) >= max_poems:
                    break

            if word_added:
                matched_words.append(word)
            continue

        url = f"{POETRYDB_BASE}/lines/{requests.utils.quote(word)}"
        try:
            resp = requests.get(url, timeout=timeout)
        except requests.RequestException as exc:
            had_http_error = True
            last_status = f"Network error ({type(exc).__name__})"
            continue

        if resp.status_code == 404:
            # Cold/uncommon word has no matching lines in PoetryDB
            continue

        if resp.status_code != 200:
            had_http_error = True
            last_status = resp.status_code
            continue

        try:
            data = resp.json()
        except ValueError:
            had_http_error = True
            last_status = "Invalid JSON"
            continue

        # PoetryDB returns a dict with "status": 404 when nothing matches
        if isinstance(data, dict):
            if data.get("status") == 404:
                continue
            had_http_error = True
            last_status = data.get("status", "Unexpected response")
            continue

        if not isinstance(data, list) or len(data) == 0:
            continue

        word_added = False
        for item in data:
            if not isinstance(item, dict):
                continue
            title = item.get("title", "Untitled")
            author = item.get("author", "Unknown")
            lines = item.get("lines", [])
            key = (title.lower(), author.lower())
            if key in seen_titles or not lines:
                continue

            seen_titles.add(key)
            poems.append({
                "title": title,
                "author": author,
                "lines": lines,
                "matched_word": word,
            })
            word_added = True

            if len(poems) >= max_poems:
                break

        if word_added:
            matched_words.append(word)

    if poems:
        error = None
        if len(poems) < max_poems:
            error = (
                f"Only found {len(poems)} of {max_poems} poems. "
                "Some vibe words may be too rare for PoetryDB."
            )
            if had_http_error:
                error += f" A PoetryDB API error also occurred (status: {last_status})."
        return {
            "poems": poems,
            "matched_words": matched_words,
            "error": error,
        }

    if had_http_error:
        return {
            "poems": [],
            "matched_words": [],
            "error": (
                f"PoetryDB API error (status: {last_status}). "
                "Please try again or choose No to generate a new set of vibe words."
            ),
        }

    return {
        "poems": [],
        "matched_words": [],
        "error": (
            "No poems found for these vibe words—some words may be too rare for PoetryDB. "
            "Click No to generate another set of vibe words."
        ),
    }