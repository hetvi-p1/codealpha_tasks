from flask import Flask, render_template, request, session, redirect
import matplotlib.pyplot as plt
import requests
import csv

app = Flask(__name__)
app.secret_key = "secret"

portfolio = []

# LOGIN
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        session["user"] = request.form["username"]
        return redirect("/dashboard")
    return render_template("login.html")

# DASHBOARD
@app.route("/dashboard", methods=["GET", "POST"])
def dashboard():
    total = 0

    if request.method == "POST":
        stock = request.form["stock"].upper()
        qty = int(request.form["quantity"])

        # Free API (fake/demo price fallback)
        try:
            url = f"https://api.coingecko.com/api/v3/simple/price?ids={stock.lower()}&vs_currencies=usd"
            data = requests.get(url).json()
            price = list(data.values())[0]["usd"]
        except:
            price = 100  # fallback

        total_price = price * qty
        portfolio.append((stock, qty, total_price))

    for item in portfolio:
        total += item[2]

    # PIE CHART
    if portfolio:
        labels = [i[0] for i in portfolio]
        values = [i[2] for i in portfolio]

        plt.figure()
        plt.pie(values, labels=labels, autopct="%1.1f%%")
        plt.title("Portfolio Distribution")
        plt.savefig("static/chart.png")
        plt.close()

    return render_template("dashboard.html",
                           portfolio=portfolio,
                           total=total,
                           user=session.get("user"))

# SAVE CSV
@app.route("/save")
def save():
    with open("portfolio.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Stock", "Qty", "Total"])
        writer.writerows(portfolio)
    return "Saved!"

if __name__ == "__main__":
    app.run(debug=True)
    