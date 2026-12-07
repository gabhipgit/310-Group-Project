"My AI use followed the stage listed at the top of the assignment: [Stage 4]."

AI draft: check me. Date: 2026-12-06
AI draft: check me. P3/co-pilot_chat_transcripts.json — no P3 chat transcript file was found in the project; prior P3 chat requests were reviewed through the local session history.
AI draft: check me. P3/app.py — used AI help to add `_extract_tracks()`, `_parse_words_list()`, and update `data()` to handle initial Gemini generation, No/regeneration, Yes/confirmation, vibe persistence, and PoetryDB results.
AI draft: check me. P3/gemini.py — used AI help to implement `parse_vibe_response()` for JSON/fenced responses and `regenerate_vibes()` to avoid previously rejected words with model fallback retries.
AI draft: check me. P3/poetry.py — used AI help to implement `fetch_poems_for_words()` and handle 404, non-200, network, invalid-JSON, no-match, duplicate-poem, and five-poem limit cases.
AI draft: check me. P3/test_app.py — used AI help to add and reason through success, regeneration, rare-word 404, and 503/API-status tests.
AI draft: check me. P3/templates/data.html — used AI help to build and explain the two-column tracks-and-vibes layout, confirmation controls, poem browsing, and error/empty states.
AI draft: check me. P3/templates/home.html — used AI help to build and explain the Last.fm username form and error/Last.fm account guidance.
AI draft: check me. P3/ — previous chats also asked for line-by-line explanations of Gemini fallback/retry code and Flask JSON parsing, why Last.fm response data appears in the terminal, and how to view earlier chat history.
AI draft: check me. Reflection:
 

AI draft: check me. Date: 2026-12-06
AI draft: check me. P3/gemini.py — added `SAVED_POEMS_FILE` and `add_to_saved_poems(vibe_words, poems)` to save each unique vibe word with its matching poem title, author, and lines.
AI draft: check me. Reflection:

AI draft: check me. Date: 2026-12-06
AI draft: check me. P3/saved_poems.json — used terminal sample inputs to check `add_to_saved_poems()`; saved the sample vibe words "harbor" and "lantern" with their associated poem details.
AI draft: check me. Reflection: