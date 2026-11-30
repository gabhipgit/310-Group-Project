Pick one function or route in your project that you understand well. Without AI, write:


def get_recent_tracks(user, limit=10):
    r = requests.get("https://ws.audioscrobbler.com/2.0/", params={
    "method": "user.getrecenttracks",
    "user": user,
    "api_key": key,
    "format": "json",
    "limit": limit,
    })
    #print(r.status_code)
    #print(r.json())
    return r.status_code, r.json()

I understand the get_recent_tracks function pretty well. 
What it does: 
This function sends a request to Last.fm's api to get a user last 10 recently played tracks' data (more than just sone name, and singer, but the other fields like artist mbid, time listened to, streamable, etc) + status code. It does so by using the requests method (and the root link), but also takes in a user param which is passed in from the user though the home page, and last.fm's method user.getrecenttracks. it uses the inputted user(name) to find their data on last.fm and give back their 10 last played songs. (the actual formating of the list doesn't happen here)

On the diagram it would sit in the blue box- taking in the "user" field, and returning the "tracks" field. 

If the user input is empty, this method will not be set to run. /data has if/else statements to catch empty, missing, or invalid users before running this method. 
If the user is valid, but they don't have listening data /data also checks to make sure tracks != 0, or it will send a message to listen to more music first, /data has a message to show if status codes show an API error. Data.html has default values for unknown tracks or artists, and if no recent tracks were found. 

I'd add an error message check based off the status_code here so it wouldn't have to check in future methods.  This would go before the return line and just check if code status != 200, then it would return an error message.

The commit where this code last changed (paste the link): https://github.com/gabhipgit/310-Group-Project/commit/509b0586a005204dfed17acc5bc6c0c1abe26b45#diff-715ae357caa094eda1622641ec7bd47e7581248bfdc3d0d2607a710c4b5b297e


One problem in the AI's app that you or the AI review found, in your own words: what went wrong and how you'd spot it next time
One problem pointed out from HW5 in my own words was that there were a few areas with redunaunt code, as well as lack of code handling timeout issues. This means that a page could be loading for a long time without any promise of results. Next time i'd spot this by looking over the code before submitting and seeing if there are any files, or even methods where similar lines tend to be doing the same things. I'd also spot the lack of timeout prevention code by making sure I add timeout exception catches. 

Does your project have the same kind of problem anywhere? Where, or why not?
I definitely think my code could benefit from timeout exception catches because the loading from the home page to data page can take awhile, so it would be useful to add a timeout exception when the time waiting becomes unhelpful to producing actual results. 