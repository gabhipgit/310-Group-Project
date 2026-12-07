# Testing

### Tester 1: UW Junior in Environmental Science
**How they're in our audience:** A regular music listener who has recently been wanting to explore more poetry and feels that the overall "vibe" they enjoy in music overlaps closely with the kind of poetry they gravitate toward.
**What we asked them to do:** Enter their Last.fm username on the home page, review the generated vibe words, decide whether the words matched their songs, and read through the matched poems.
**What we saw:** They liked the initial set of vibe words right away and confirmed ("Yes") to fetch the 5 poems. However, after confirming, they couldn't immediately find the poems on the page—because the poem section is below both the track and vibe word columns, they didn't realize they needed to scroll down to see the results.
**Change made because of it:** Add a clear visual cue letting users know that their poems have been generated below.

### Tester 2: UW Senior in Human Centered Design & Engineering (HCDE)
**How they're in our audience:** An active music listener who doesn't normally read poetry, but was curious to see what kind of poems could reflect or describe their personal taste in music.
**What we asked them to do:** Enter their Last.fm username, evaluate whether the generated vibe words felt accurate to their music taste (regenerating if needed), and browse through the matched poems.
**What we saw:** They didn't feel the first set of vibe words captured their taste, so they regenerated a new set that fit much better. Once the poems loaded, they felt a bit frustrated to scroll all the way down to reach the "Next Poem" button at the bottom and they have to scroll all the way back up to read the new poem from the beginning.
**Change made because of it:** Place "Previous Poem" / "Next Poem" navigation buttons at both the top and bottom of the poem viewer.

### Tester 3: UW Student who's frequently an avid music listener and enjoys seeing his music stats analyzed. 
* **How they're in our audience:** This tester fits well with our targeted audience because they enjoy tracking their listening stats, and has enough technical knowledge to navigate our app without getting too lost on how to operate this tech. Also he enjoys seeing how his listening stats can be used to personalize other experiences for him. 
* **What we asked them to do:** Since LastFm's api now requires a pro account, we asked him to just test out the website from our personal computer: Stating from the step of running the flask app command. 
* **What we saw:** Was a little confused because of the long wait time, and only realized they were still waiting for the API by seeing the loading wheel on the tab. They liked seeing the poems once it finally got to that part though. 
* **Change made because of it:** Add a loading message if username is valid. 

---

## Run check
**Who outside our team ran it from `README.md`:** Because of LastFM's update on December 1, 2026 obtaining their API key is no longer free. Unfourtunately, this means we were unable to have someone outside the team run it from their own device, since we couldn't find an additional person with LastFM pro.  
**Where they got stuck:** However, when having someone else try to run it on our device during the designated class time, we found that they got stuck figuring out how to even start to run it because of our lack of detail in the README.md steps
**What we fixed:** To fix this, we updated the README to be more specific, and made sure the listed Steps clearly listed what to put into the terminal to get the app working on a browser.  

---

## Tests
All 4 automated unit tests in `test_app.py` were tested using `python3 -m pytest`:

1. `test_confirm_vibes_returns_up_to_five_poems` **PASS** Verifies that confirming vibe words (`POST /data` with `action="confirm"`) retrieves matching poems from PoetryDB, renders poems in the response, and caps the list at 5 poems 
2. `test_no_vibes_triggers_regeneration` **PASS** Verifies that choosing to regenerate vibe words (`POST /data` with `action="regen"`) calls `regenerate_vibes()` and returns a new set of vibe words instead of keeping the declined words.
3. `test_rare_words_return_clear_message_no_poems` **PASS** Verifies that when PoetryDB returns HTTP `404`, `fetch_poems_for_words()` returns an empty poem list with a clear `"No poems found..."` error message.
4. `test_poetrydb_non_200_status_code_handled` **PASS** Verifies that non-200 HTTP responses from PoetryDB are reported with an error message containing the status code.