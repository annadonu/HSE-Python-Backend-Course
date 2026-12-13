from pathlib import Path

from flask import Flask, jsonify, request
from dotenv import dotenv_values

from controllers import operation


app = Flask(__name__)


def get_port() -> int:
    config = dotenv_values(Path(__file__).with_name(".env"))
    port = config.get("PORT")

    if port is None:
        return 5000

    try:
        return int(port)
    except ValueError:
        return 5000


def get_debug() -> bool:
    config = dotenv_values(Path(__file__).with_name(".env"))
    debug = config.get("DEBUG") or "False"

    return debug.lower() in ("true", "1", "yes", "on")


@app.route("/")
def server_info() -> str:
    return "My server"


@app.route("/author")
def author():
    author_info = {
        "name": "Anna",
        "course": 2,
        "age": 19,
    }

    return jsonify(author_info)


@app.route("/sum")
def runner():
    a = request.args.get("a", type=int)
    b = request.args.get("b", type=int)

    return jsonify({"sum": operation(a, b)})


if __name__ == "__main__":
    app.run(debug=get_debug(), port=get_port())
