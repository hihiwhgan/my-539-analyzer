import os

from flask import Flask, abort, send_from_directory

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Only the site's public files are served; everything else 404s.
ALLOWED_FILES = {
    "index.html",
    "car.html",
    "pillar.html",
    "predictor.js",
    "data.json",
}


@app.route("/")
def index():
    return send_from_directory(BASE_DIR, "index.html")


@app.route("/<path:filename>")
def static_files(filename):
    if filename not in ALLOWED_FILES:
        abort(404)
    return send_from_directory(BASE_DIR, filename)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
