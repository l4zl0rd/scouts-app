#!/usr/bin/env python3

from flask import Flask
import os


app = Flask("scouts_quiz")
# Load from environment variable (preferred)
# Or generate securely: app.config['SECRET_KEY'] = os.urandom(32)
# TODO: (mentor) You should NOT store any secrets in code
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'your-random-key-here')


if __name__ == "__main__":
    from route import *
    # Should we make port configurable? Set it in the config and get it from there.
    # The config could get it from an env variable or from a yaml file
    app.run(port=8000)
