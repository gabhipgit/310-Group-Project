## What it does, in 2–3 plain sentences. Point to where it sits on your team's diagram.
The `/data` route takes a Last.fm username from the form (`username`),
calls the Last.fm API for the user's 10 most recent tracks, then sends
them to Gemini to generate "Your Vibe". It shows the tracks and the vibe
on the page. On the team diagram, it's the arrow from the username form
→ Last.fm call → Gemini → results page.

## What happens if the input is empty, the API fails, or the JSON file doesn't exist yet
- Empty input: the page asks the user to fill out the username field.
- Invalid username: The page shows "user not found".

## One small change you could make by hand (for example: add a field, change a message, sort the results), and which lines you'd touch
I would open templates/home.html, find the <form>'s submit button (<button type="submit"> or <input type="submit">), and change its label text from 'LOG IN' to 'Find your vibes' 
## The commit where this code last changed (paste the link)
https://github.com/gabhipgit/310-Group-Project/commit/02221db6b0a4a77c7850212f561d7cb8cc8d29e3
