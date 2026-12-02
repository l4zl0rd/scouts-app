from flask import abort, flash, redirect, render_template, request, session, url_for
from . import app
from .facts import find_fact, load_facts
from .quiz import is_correct, make_question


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


@app.route("/quiz")
def quiz():
    return render_template("quiz.html", q=make_question(FACTS))


@app.post("/answer")
def answer():
    fact = find_fact(FACTS, request.form.get("fact_id", ""))
    if fact is None:
        abort(400)

    correct = is_correct(
        request.form.get("answer", ""),
        fact["answer_hu"],
    )

    # Update the score and streak.
    session["score"] = session.get("score", 0)
    session["streak"] = session.get("streak", 0)

    if correct:
        session["score"] += 1
        session["streak"] += 1
    else:
        session["streak"] = 0

    flash("Correct!" if correct else f"Not quite: {fact['answer_hu']}")
    return redirect(url_for("result"))


@app.route("/result")
def result():
    return render_template(
        "result.html",
        score=session.get("score", 0),
        streak=session.get("streak", 0),
    )

