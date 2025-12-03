from flask import Flask

app = Flask(__name__)

@app.route("/")
def to_do_app():
    return "<p> Hello , This is to-do app which will be implemented <p>"