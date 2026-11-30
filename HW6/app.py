# app.py: the routes for the books app.
# SKELETON: the whole path works (form → /results → results page) with fake data.
# Next: replace one piece at a time, and commit each time something works.
from flask import Flask, render_template, request   # request (Flask), not requests!
from lastfm import get_recent_tracks

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    message = None
    user = None
    submitted_username = ""

    if request.method == "POST":
        submitted_username = request.form.get("username", "").strip()
        if submitted_username == "":
            message = "Please enter a username."
        else:
            status_code, response = get_recent_tracks(submitted_username)
            if (
                status_code != 200
                or not isinstance(response, dict)
                or "error" in response
            ):
                message = "Username not recognized"
            else:
                user = submitted_username

    return render_template(
        "home.html",
        message=message,
        submitted_username=submitted_username,
        user=user,
    )


# @app.route("/data")
# def data():
#     # 1. Read the search term from the form
#     author = request.args.get("author_search", "").strip()

#     # 2. Empty input? → home page + message (check BEFORE calling the API)
#     if author == "":
#         return render_template("home.html", message="Type a search first.")

#     # 3. Call the API (fake data for now)
#     books = get_books_real(author)
#     #books = None

#     # 4. API error? (get_books returned None) → home page + message
#     if books is None:
#         return render_template("home.html", message="API Error- Books Not Found")

#     # 5. No results, or nothing useful to show? → home page + message
#     if len(books) == 0:
#         return render_template("results.html", message="No Results found.")
#     # 6. Otherwise → results page
#     return render_template("results.html", books=books, author=author)
