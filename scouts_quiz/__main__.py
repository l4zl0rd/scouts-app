#!/usr/bin/env python3

import sys
from . import app

if __name__ == "__main__":
    debug = "--debug" in sys.argv
    app.run(port=8000, debug=debug)