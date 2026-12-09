#!/usr/bin/env python3 

from __init__ import app
from flask import render_template, request, session, flash, redirect, make_response, url_for
from dbutil import get_fact, get_question, get_random_fact_id, seperate_choices
import uuid
from random import shuffle


one_year_seconds = 60*60*24*365


map_type_to_answer = {
    'MAP_CITIES' : 'city_map.png',
    'MAP_WATER' : 'water_map.png',
    'MAP_PEAKS' : 'peak_map.png',
    'MAP_MOUNTAIN_RANGES' : 'range_map.png',
    'MAP_COUNTRIES' : 'country_map.png',
    'MAP_LANDSCAPES' : 'landscape_map.png',
    'MAP_REGIONS' : 'region_map.png'
}


@app.route("/")
def root():
    return render_template("welcome.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/fact/<string:fact_id>")
def show_fact(fact_id: str):
    fact = get_fact(fact_id)
    return render_template("fact.html", fact=fact)


@app.route("/question/<string:exam>")
def show_question(exam: str):
    if not session.get("question_buckets", {}):
        session["question_buckets"] = {}

    fact_id = get_random_fact_id(exam, session["question_buckets"])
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
    else:
        session['correct_answer'] = question_details[2]
        return render_template("question.html", question=question, question_type=question_type, exam=exam, score=session['score'], streak=session['streak'])
        
    


@app.route("/question/<string:exam>/resultMC", methods=['POST'])
def process_MC(exam: str):
    choice = request.form.get("choice")
    correct = session.pop('correct_answer')
    buckets = session['question_buckets']
    fact_id = session['fact_id']

    if choice == correct:
        session['score'] += 1
        session['streak'] += 1

        buckets[fact_id] = buckets.get(fact_id, 0) + 1

        flash("Ez az!", category='success')
    else:
        session['streak'] = 0
        buckets[fact_id] = 0
        flash(f"Majdnem. Válasz: {correct}.", category='error')

    session["question_buckets"] = buckets
    return redirect(url_for("show_question", exam=exam))


@app.route("/question/<string:exam>/resultMAP/<string:choice>", methods=['GET'])
def process_MAP(exam: str, choice: str):
    correct = session.pop('correct_answer')
    if choice == correct:
        session['score'] += 1
        session['streak'] += 1
        flash("Ez az!", category='success')
        return redirect(url_for("show_question", exam=exam))
    else:
        session['streak'] = 0
        flash(f"Majdnem. Jelölted: {choice}. Válasz: {correct}.", category='error')
        return render_template("correct_map.html", map_type=map_type_to_answer.get(session['question_type']), exam=exam)


@app.route("/question/<string:exam>/resultSA", methods=['POST'])
def process_SA(exam: str):
    choices = request.form.getlist("choice")
    correct = session.pop('correct_answer')
    if sorted(choices) == sorted(correct):
        session['score'] += 1
        session['streak'] += 1
        flash("Ez az!", category='success')
    else:
        session['streak'] = 0
        flash(f"Majdnem. Válasz: {', '.join(correct)}.", category='error')
    return redirect(url_for("show_question", exam=exam))


@app.after_request
def set_cookie(response, max_age=one_year_seconds):
    cookie_set = False

    # Check if this is a browser
    if 'browser_id' in session:
        return response

    # Check if cookie is already set
    if cookie_set:
        return response

    # Check if variables are in place
    if not session.get('score', 0):
        session['score'] = 0
    if not session.get('streak', 0):
        session['streak'] = 0
    if not session.get('question_buckets', {}):
        session["question_buckets"] = {}

    # If cookie not, set it
    browser_id = str(uuid.uuid4())
    session['browser_id'] = browser_id
    response.set_cookie('scout_cookie', browser_id, max_age=max_age, httponly=True, secure=True)
    return response


@app.route("/forget_me")
def delete_my_cookie():
    response = make_response(redirect(url_for('root')))
    response.delete_cookie('scout_cookie', path="/")
    session.clear() 
    set_cookie(response)
    return response