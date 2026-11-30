from flask import Flask, render_template, request   # request (Flask), not requests!
from lastfm import get_recent_tracks


app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")
# @app.route("/", methods=["GET", "POST"])
# def home():
#     message = None
#     user = None
#     submitted_username = ""

#     if request.method == "POST":
#         submitted_username = request.form.get("username", "").strip()
#         if submitted_username == "":
#             message = "Please enter a username."
#         else:
#             status_code, response = get_recent_tracks(submitted_username)
#             if status_code != 200 or not isinstance(response, list):
#                 message = response
#             else:
#                 user = submitted_username

#     return render_template(
#         "home.html",
#         message=message,
#         submitted_username=submitted_username,
#         user=user,
#     )


@app.route("/data")
def data():
    message = None
    user = None
    submitted_username = ""


    # 1. Read the search term from the form
    user = request.args.get("username", "").strip()

    # 2. Empty input? → home page + message (check BEFORE calling the API)
    if user == "":
        return render_template("home.html", message="Enter a username.")
    else:
        status_code, response = get_recent_tracks(user)
        if status_code != 200 or not isinstance(response, dict) or "error" in response:
            return render_template("home.html", message="User not found")
            message = response
        else:
        #tracks = get_recent_tracks(user)
            #user = submitted_username

    # 3. Call the API (fake data for now)
            tracks = get_recent_tracks(user)
   

    # 4. API error? (get_recent_tracks returned None) → home page + message
            #return render_template("home.html", message="API Error- Tracks Not Found")

    # 5. No results, or nothing useful to show? → home page + message
            if len(tracks) == 0:
                return render_template("data.html", message="Not enough data: Listen to more music first")
    # 6. Otherwise → results page
            return render_template("data.html", tracks=tracks, user=user)


