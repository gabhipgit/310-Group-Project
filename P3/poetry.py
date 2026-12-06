# AI-ASSISTED: Used AI to write fetch_poems_for_words() for querying the PoetryDB /lines/<word> endpoint,
# and handling 404/non-200 HTTP errors cleanly.
import requests

POETRYDB_BASE = "https://poetrydb.org"


def fetch_poems_for_words(words, max_poems=5, timeout=8):
    """Search PoetryDB for up to max_poems poems matching the given vibe words.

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
        return {
            "poems": poems,
            "matched_words": matched_words,
            "error": None,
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