from flask import Flask

app = Flask(__name__)

print(__name__)

@app.route("/")
def hello_world():
    return "Hello, World!"

@app.route('/kitty')
def hello_kitty():
    return "Hello, Kitty!"

if __name__ == "__main__":
    app.run()   