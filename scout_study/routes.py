from flask import render_template
from . import app


@app.route("/")
def home():
    return render_template("home.html", name="Laszlo")


@app.route("/about")
def about():
    return "The Scouts App helps scouts study."
