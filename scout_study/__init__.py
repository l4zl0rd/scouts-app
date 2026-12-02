import os

from flask import Flask

app = Flask(__name__)
app.config.from_mapping(
    SECRET_KEY=os.environ.get("SECRET_KEY", "dev-only-not-secret"),
)

from . import routes    # noqa: E402,F401
