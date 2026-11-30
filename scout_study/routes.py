from flask import abort, render_template
from . import app
from .facts import find_fact, load_facts


FACTS = load_facts()


@app.route("/")
def home():
    return render_template("home.html", name="Laszlo")


@app.route("/about")
def about():
    return "The Scouts App helps scouts study."


@app.route("/facts")
def fact_list():
    return render_template("facts.html", facts=FACTS)


@app.route("/facts/<fact_id>")
def fact_detail(fact_id):
    fact = find_fact(FACTS, fact_id)
    if fact is None:
        abort(404)
    return render_template("fact.html", fact=fact)