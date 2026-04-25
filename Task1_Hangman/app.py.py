from flask import Flask, render_template, request, session, redirect, url_for
import random

app = Flask(__name__)
app.secret_key = "secret123"

words = ["apple", "banana", "mango", "orange", "grapes"]

# LOGIN PAGE
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        session["user"] = request.form["username"]
        return redirect("/game")
    return render_template("login.html")


# GAME PAGE
@app.route("/game", methods=["GET", "POST"])
def game():
    if "word" not in session:
        session["word"] = random.choice(words)
        session["guessed"] = []
        session["wrong"] = 0
        session["score"] = 0

    word = session["word"]
    guessed = session["guessed"]

    if request.method == "POST":
        letter = request.form["letter"]

        if letter not in guessed:
            guessed.append(letter)
            session["guessed"] = guessed

            if letter not in word:
                session["wrong"] += 1
                session["score"] -= 1
            else:
                session["score"] += 2

    display = ""
    for l in word:
        display += l + " " if l in guessed else "_ "

    win = "_" not in display
    lose = session["wrong"] >= 6

    # SAVE SCORE
    if win or lose:
        with open("leaderboard.txt", "a") as f:
            f.write(f"{session['user']} - {session['score']}\n")

    return render_template("index.html",
                           display=display,
                           wrong=session["wrong"],
                           win=win,
                           lose=lose,
                           word=word,
                           score=session["score"],
                           user=session["user"])


# LEADERBOARD
@app.route("/leaderboard")
def leaderboard():
    try:
        with open("leaderboard.txt", "r") as f:
            data = f.readlines()
    except:
        data = []
    return render_template("leaderboard.html", data=data)


# RESET
@app.route("/reset")
def reset():
    session.pop("word", None)
    session.pop("guessed", None)
    session.pop("wrong", None)
    session.pop("score", None)
    return redirect("/game")


if __name__ == "__main__":
    app.run(debug=True)