A user can enter in their username to get their last 10 listened to tracks with 10 generated vibe words. 

delete later: code plan
Routes(HTML PAGES):
- / (enter username page) (aka home template)
- /data tracks page w/ AI word association

Py pages:
- app.py (the routes)
- lastfm.py: uses username info from "/" access user's recent listening, data displayed on "/data"
    - should display message if username not recognized, and inform user they need a last.fm account if they want their history analyzed
    - last 10 played tracks with their respective artist (and possible timestamp) should be displayed
-  gemini.py: data displayed on "/data" 
    - should take the last 10 tracks from last.fm and generate 10 words that describe the vibe. 
    - Should save vibe summary into a json
