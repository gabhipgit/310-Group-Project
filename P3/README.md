# README

## Who it's for:
Tracks and Poetry is for music listeners and poetry readers who already track what they play on Last.fm and want a creative way to connect their current listening habits with literature.

Their main friction is that searching a poetry database with random keywords often turns up generic, mismatched, or zero results.

## What they get:
Users get a single guided flow that turns their last 10 tracks into concrete vibe words. They can approve or regenerate those words, and then receive up to 5 matching poems to read one at a time. Existing music apps show stats or playlists, but they don't match those records to concrete imagery words and corresponding poems.

## Design choices, and why: where it lives: 

We chose to have a textbox in the web page where the user enters in their email by manually typing. This lives on the home page, and immediately acts once the user presses "Enter" or hits "Log in". The inputted username info will be stored to find the users last.fm account (assuming the user put in a registered account). To account for when things go wrong, we give the user red error messages that tell them what went wrong. This could be lines reminding the user that they need to fill out the username field, that a user was not found by the username entered, or that an API error occured, and so no tracks could be found.

We also chose to have the last 10 recently listened-to songs, 10 vibe words, and 5 poems. With 10 songs, it should have enough music context for the AI to generate 10 words (at least 1 word per song). With those 10 words, it adds for extra wiggle room when finding 5 poems just in case PoetryDB (where we get our poems from) does not associate certain words with poems, or in the case that certain words are only associated with a single poem. Since we have more vibe words (aka search terms) then required poems, it should help with retrieving poems. In the case that there are still not enough poems provided, we will explain this situation to the user via a message displayed on the screen.  

Another design choice we made was to have the AI confirmation of vibe words to occur as a pop-up screen. This lives in the web page that contains the data (the users' listening history and vibes) It acts as soon as the user recieves their listening history and vibe words, this way if they don't like the generated vibe, they can ask for a new one before the poems are given. This particular choice remembers the user's choice. If they say yes, this choice will remember the user's accepted vibe words. Since the songs and vibes are generated before this pop-up, the main thing that could go wrong is that the user does not like the generated vibes, in which case they'd press no, and new vibe words would be generated. The user would not be able to get rid of the pop-up unless they select yes or no first. 

FILL IN ONCE COMPLETED: WHY WE CHOSE TO SAVE POEMS AND CONNECTED VIBE WORDS IN JSON AND WHY USERS WON"T SEE THIS SAVED FILE. web page, chat, email, a screen, something physical), when it acts, what it remembers, and what happens when things go wrong (the API is down, it finds nothing, the user makes a mistake)

POSSIBLE FILL IN ONCE COMPLETED: WHY WE MADE THE CHANGE AFTER USER TESTING

## Technical choices, and why: your two outside resources, your depth item, and what you save in JSON
For our two outside resources, we chose to use the music tracking API: Last.FM, and the poetry API: Poetry.DB. We specifically chose Last.FM because we wanted to use data that felt personal to the user- in this case, their music history; That way user's will be more motivated/intrigued by the poem results. It will feel unique and tailored to them. We specifically chose to use Poetry.DB because it was the largest database of poems we had access to for free. It allowed us the best chance of providing a wide array of poems to users.

Our Depth Item is an AI step with a human check. 
Adding AI into our project adds an additional appeal to the audience by allowing their listening data to be further looked at (analyzed) in order to recieve a unique descriptive word for their music taste. (Which will be used to find poems catered towards the user)

FILL IN ONCE COMPLETED: WHY WE CHOSE TO SAVE POEMS AND CONNECTED VIBE WORDS IN JSON AND WHY USERS WON"T SEE THIS SAVED FILE. web page, chat, email, a screen, something physical), when it acts, what it remembers, and what happens when things go wrong (the API is down, it finds nothing, the user makes a mistake)

## How to run it: numbered steps from a fresh clone (with requirements.txt and .env.example in the repo). Deployed? Add the URL.

CHECK ONCE EVERYTHING IS WORKING THAT THESE STEPS ARE CORRECT 
1. In the terminal, enter 'git clone https://github.com/gabhipgit/310-Group-Project/tree/main/P3' to try this project for yourself! (Heads up: You will need an Last.fm Pro account to get a working API key.)
2. Then enter, 'cd "P3"' to get on the correct branch 
3. Run, 'pip install -r requirements.txt' to make sure all the required installations for this project happen. 
4. In the '.env.example" folder, paste in your own keys and usernames.
5. Start the app by running 'flask --app app  run --debug' in the terminal
6. Paste the link given in the terminal into your browser, and enjoy! 

## What's hand-written vs. AI-generated: a one-sentence summary and a link to your P3/ai_use.md with more details. 
The HTML Pages, and any code sections listed as AI-Written (usually created to debug certain sections throughout this folder) were AI-generated with careful AI promting, including inputting specs, checks, and asking for explainations; However, everything else, including comments describing AI generated code were hand-written. 

Link to ai_use.md here: INPUT LINK ONCE EVERYTHIN IS COMPLETED 

## Limitations and next steps: be honest; this is a sign you know your project, not a weakness. 
FILL IN ONCE POEM IS CONNECTED AND JSON IS SAVED
Limitations: 2–4 things it doesn't do well yet, and why. Think about: data (an API with gaps, rate limits, only one city), people (who it doesn't work for yet), and failures you know about but didn't fix. Example: "The trail API has no data outside Washington, so the app only works for local hikes."
Next steps: the 2–3 changes you'd make next, most important first, and what each would fix. At least one should come from your testing with people. Example: "Testers didn't notice the save button, so we'd move it next to each result."