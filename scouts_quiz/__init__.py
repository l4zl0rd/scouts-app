#!/usr/bin/env python3

import os
from flask import Flask


app = Flask("scouts_quiz")
secret_key = os.environ.get("SECRET_KEY")
app_port = os.environ.get("PORT", 8080)

if not secret_key:
    raise RuntimeError("SECRET_KEY is not configured")

app.config["SECRET_KEY"] = secret_key
app.config["PORT"] = app_port

from . import route

if __name__ == "__main__":
    # Should we make port configurable? Set it in the config and get it from there.
    # The config could get it from an env variable or from a yaml file
    app.run(port=app_port)
