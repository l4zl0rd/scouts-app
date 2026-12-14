#!/usr/bin/env python3 

import uuid
from random import shuffle
from flask import render_template, request, redirect, make_response, url_for, send_from_directory
from . import app
from .facts import get_fact, get_question, get_random_fact_id, seperate_choices, facts_cache
from .stats import get_session, record_success, record_failure
from .ui import success, failure
from .map_handling import get_empty_map_and_items, question_type_to_answer_map


one_year_seconds = 60*60*24*365


@app.route("/")
def root():
    return render_template("welcome.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/fact/<string:fact_id>")
def show_fact(fact_id: str):
    fact = get_fact(fact_id)
    if not fact:
        return render_template("404.html", fact=fact_id)
    return render_template("fact.html", fact=fact)


@app.route("/question/<string:exam>")
def show_question(exam: str):
    session = get_session()

    fact_id = get_random_fact_id(exam, session["question_buckets"])
    if not fact_id:
        return render_template("404.html", exam=exam)
    question_details = get_question(fact_id)
    question_type = question_details[0]
    question = question_details[1]
    choices = question_details[2:]
    session['question_type'] = question_type
    session['fact_id'] = fact_id

    if fact_id not in session["question_buckets"]:
        session["question_buckets"][fact_id] = 0

    if question_type == "MC":
        session['correct_answer'] = question_details[2]
        shuffle(choices)
        return render_template("question.html", question=question, choices=choices, question_type=question_type, exam=exam, score=session['score'], streak=session['streak'])
    elif question_type == 'SA':
        choices = seperate_choices(choices)
        shuffle(choices)
        session['correct_answer'] = seperate_choices([question_details[2]])
        return render_template("question.html", question=question, choices=choices, question_type=question_type, exam=exam, score=session['score'], streak=session['streak'])
    elif question_type[0:3] == 'MAP':
        blank_map, item_list, item_type = get_empty_map_and_items(question_type)
        session['correct_answer'] = question_details[2]
        return render_template("question.html", question=question, question_type=question_type, exam=exam, score=session['score'], streak=session['streak'], blank_map=blank_map, item_list=item_list, item_type=item_type)
    elif question_type == "FRQ":
        return render_template("question.html", question=question, choices=choices, question_type=question_type, exam=exam, score=session['score'], streak=session['streak'])

@app.route("/question/<string:exam>/resultMC", methods=['POST'])
def process_multi_choice(exam: str):
    session = get_session()
    correct = session.pop('correct_answer')
    fact_id = session['fact_id']

    if request.form.get("choice") == correct:
        record_success(fact_id)
        success("Ez az!")
    else:
        record_failure(fact_id)
        failure(f"Majdnem. Válasz: {correct}.")

    return redirect(url_for("show_question", exam=exam))


@app.route("/question/<string:exam>/resultMAP/<string:choice>", methods=['GET'])
def process_map(exam: str, choice: str):
    session = get_session()
    correct = session.pop('correct_answer')
    if choice == correct:
        record_success(session['fact_id'])
        success("Ez az!")
        return redirect(url_for("show_question", exam=exam))
    else:
        record_failure(session['fact_id'])
        failure(f"Majdnem. Jelölted: {choice}. Válasz: {correct}.")
        return render_template("correct_map.html", map_type=question_type_to_answer_map.get(session['question_type']), exam=exam)


@app.route("/question/<string:exam>/resultSA", methods=['POST'])
def process_select_all(exam: str):
    session = get_session()
    choices = request.form.getlist("choice")
    correct = session.pop('correct_answer')
    if sorted(choices) == sorted(correct):
        record_success(session['fact_id'])
        success("Ez az!")
    else:
        record_failure(session['fact_id'])
        failure(f"Majdnem. Válasz: {', '.join(correct)}.")

    return redirect(url_for("show_question", exam=exam))


@app.after_request
def set_cookie(response, max_age=one_year_seconds):
    session = get_session()

    # Check if this is a browser
    if 'browser_id' in session:
        return response

    # If cookie not, set it
    browser_id = str(uuid.uuid4())
    session['browser_id'] = browser_id
    response.set_cookie('scout_cookie', browser_id, max_age=max_age, httponly=True, secure=True)
    return response


@app.route("/forget_me", methods=["POST"])
def delete_my_cookie():
    session = get_session()
    response = make_response(redirect(url_for('root')))
    response.delete_cookie('scout_cookie', path="/")
    session.clear() 
    return response


@app.route('/favicon.ico')
def favicon():
    return send_from_directory(app.static_folder, 'scouts-app-favicon.png')   


@app.route("/update_setting", methods=["POST"])
def update_setting():
    session = get_session()

    setting = request.form.get("setting")
    value = request.form.get("value") == "true"

    allowed_settings = [  # Add more switches and values
        "gamified_scoring"
    ]

    if setting not in allowed_settings:
        return "Invalid setting", 400

    session[setting] = value

    return "", 204


@app.errorhandler(404)
def not_found(e):
    return render_template('404.html'), 404