import os
from cs50 import SQL
from flask import Flask, flash, redirect, render_template, request, session
from flask_session import Session
from werkzeug.security import check_password_hash, generate_password_hash
from helpers import apology, login_required

app = Flask(__name__)

app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

db = SQL("sqlite:///garage.db")


@app.after_request
def after_request(response):
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response


@app.route("/")
@login_required
def index():
    user_id = session["user_id"]
    cars = db.execute("SELECT * FROM cars WHERE user_id = ?", user_id)
    return render_template("index.html", cars=cars)


@app.route("/add", methods=["GET", "POST"])
@login_required
def add():
    if request.method == "POST":
        model = request.form.get("model")
        year = request.form.get("year")
        color = request.form.get("color")
        horsepower = request.form.get("horsepower")
        image_url = request.form.get("image_url")
        description = request.form.get("description")

        if not model or not year or not color or not horsepower:
            return apology("must fill all required fields")

        db.execute("INSERT INTO cars (user_id, model, year, color, horsepower, image_url, description) VALUES (?, ?, ?, ?, ?, ?, ?)",
                   session["user_id"], model, year, color, horsepower, image_url, description)
        flash("Car added to your garage!")
        return redirect("/")
    else:
        return render_template("add.html")


@app.route("/car/<int:car_id>")
@login_required
def car(car_id):
    car = db.execute("SELECT * FROM cars WHERE id = ? AND user_id = ?", car_id, session["user_id"])
    if not car:
        return apology("car not found")
    return render_template("car.html", car=car[0])


@app.route("/delete/<int:car_id>", methods=["POST"])
@login_required
def delete(car_id):
    db.execute("DELETE FROM cars WHERE id = ? AND user_id = ?", car_id, session["user_id"])
    flash("Car removed from your garage!")
    return redirect("/")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        confirmation = request.form.get("confirmation")
        if not username:
            return apology("must provide username")
        if not password:
            return apology("must provide password")
        if password != confirmation:
            return apology("passwords don't match")
        try:
            db.execute("INSERT INTO users (username, hash) VALUES (?, ?)",
                       username, generate_password_hash(password, method="pbkdf2"))
        except ValueError:
            return apology("username already exists")
        rows = db.execute("SELECT * FROM users WHERE username = ?", username)
        session["user_id"] = rows[0]["id"]
        return redirect("/")
    else:
        return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    session.clear()
    if request.method == "POST":
        if not request.form.get("username"):
            return apology("must provide username", 403)
        elif not request.form.get("password"):
            return apology("must provide password", 403)
        rows = db.execute("SELECT * FROM users WHERE username = ?", request.form.get("username"))
        if len(rows) != 1 or not check_password_hash(rows[0]["hash"], request.form.get("password")):
            return apology("invalid username and/or password", 403)
        session["user_id"] = rows[0]["id"]
        return redirect("/")
    else:
        return render_template("login.html")


@app.route("/stats")
@login_required
def stats():
    user_id = session["user_id"]
    cars = db.execute("SELECT * FROM cars WHERE user_id = ?", user_id)
    if not cars:
        return render_template("stats.html", stats=None)
    most_powerful = max(cars, key=lambda x: x["horsepower"])
    least_powerful = min(cars, key=lambda x: x["horsepower"])
    newest = max(cars, key=lambda x: x["year"])
    oldest = min(cars, key=lambda x: x["year"])
    avg_hp = round(sum(c["horsepower"] for c in cars) / len(cars))
    total = len(cars)
    stats = {
        "most_powerful": most_powerful,
        "least_powerful": least_powerful,
        "newest": newest,
        "oldest": oldest,
        "avg_hp": avg_hp,
        "total": total
    }
    return render_template("stats.html", stats=stats)


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")
