#!/usr/bin/env python3

from flask import flash

def success(msg: str):
    flash(msg, category="success")


def failure(msg: str):
    flash(msg, category="error")