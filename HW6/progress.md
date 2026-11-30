# HW6 Progress
A user can enter in their username to get their last 10 listened to tracks with 10 generated vibe words. 
## Flow diagram
![Flow diagram](flow_diagram.png)

delete later: code plan
Routes(HTML PAGES):
- / (enter username page) (aka home template)
- /data tracks page w/ AI word association

## Py pages:
- app.py (the routes)
- lastfm.py: uses username info from "/" access user's recent listening, data displayed on "/data"
    - should display message if username not recognized, and inform user they need a last.fm account if they want their history analyzed
    - last 10 played tracks with their respective artist (and possible timestamp) should be displayed
-  gemini.py: data displayed on "/data" 
    - should take the last 10 tracks from last.fm and generate 10 words that describe the vibe. 
    - Should save vibe summary into a json

## What works now
- The user enters a Last.fm username on the page (`/`), and our Python calls the Last.fm API.
- If the username is not recognized, the page shows "Username not recognized". If the input is empty, the browser asks the user to fill out the field with a pop-up reminder.
- If the username is valid, the page shows a welcome message and the user's last 10 tracks.
- Screenshots: 
![Success: valid username](success.png)
![Error: username not recognized](error.png)
![Tracks list](tracks.png)
- Saved data: TODO (vibes.json, saved after Gemini returns the vibe words and loaded again after a restart)
- Run it: `requirements.txt` and `.env.example` are in the repo (TODO: check both are pushed).

## What's left for P3 (must-have first)
1. Gemini generates the vibe words from the 10 tracks, and handles errors (503, empty result).
2. The user confirms or changes the words (the human check) and the choice is saved.
3. Search PoetryDB with the confirmed words and show 5 poems, with messages for 404 or too many matches.
4. Save and load `vibes.json`, and show saved vibes after restart.
5. Write `test_app.py` (at least 2 pytest tests, 1 covering a failure) and a total of 4+ checks.
6. Test with 3 people from our audience, then make at least 1 change based on what we saw.
7. Write README.md, testing.md, P3/ai_use.md, and update .github/copilot-instructions.md.
8. Ask someone outside our team to run the app from the README (run check).
9. Demo slides (due Dec 7, 10am) and a 2-3 minute demo video.
10. Nice-to-have: favorite poems in saved_poems.json, history page, backup Gemini model.

## Design decision since P2
We changed the number of vibe words from 3 to 10. With 3 words, it was hard to find 5 poems, because some words have no poems in PoetryDB and others have only one. With 10 words, there is more cushion, so there is a higher chance of collecting 5 poems. We also renamed the /home route to /data, which holds the user's `tracks` and `vibe_words`.

## Test plan for P3
All three are UW students who listen to music often.
1. A student who listens to music while reading and looks for poems that fit their mood. Reach: study channels on Slack. Test date: Dec 2
2. A student new to poetry who doesn't know where to start. Reach: friends outside HCDE 310. Test date:Dec 2
3. A student content creator who wants poetic lines that match their music taste. Reach: DM UW student creators. Test date: Dec 3

If a tester has no Last.fm history, we give them a test account. We leave Dec 5 to change something before the P3 demo on Dec 7.