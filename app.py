import json
from datetime import datetime, timezone
import certifi
from flask import Flask, jsonify, redirect, render_template, request, url_for
from pymongo import MongoClient
from pymongo.errors import PyMongoError
from config import Config

app = Flask(__name__)
app.config.from_object(Config)


def get_submissions_collection():
    mongo_uri = Config.get_mongo_uri()
    client = MongoClient(
        mongo_uri,
        tlsCAFile=certifi.where(),
        serverSelectionTimeoutMS=5000,
    )
    db = client[Config.MONGO_DB_NAME]
    return db[Config.MONGO_COLLECTION_NAME]


# Task 1: JSON API Route
@app.route("/api", methods=["GET"])
def api_data():
    try:
        with open(Config.DATA_FILE, "r", encoding="utf-8") as file:
            records = json.load(file)
        return jsonify(records), 200
    except FileNotFoundError:
        return jsonify({"error": "Backend data file not found."}), 404
    except json.JSONDecodeError:
        return jsonify({"error": "Invalid JSON format in backend file."}), 500


# Task 2: Frontend Form & MongoDB Atlas Insertion
@app.route("/", methods=["GET", "POST"])
def index():
    error = None
    form_data = {"name": "", "email": "", "course": ""}

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        course = request.form.get("course", "").strip()
        form_data = {"name": name, "email": email, "course": course}

        if not name or not email or not course:
            error = "All fields (Name, Email, and Course) are required."
            return render_template("index.html", error=error, form_data=form_data), 400

        try:
            collection = get_submissions_collection()
            document = {
                "name": name,
                "email": email,
                "course": course,
                "submitted_at": datetime.now(timezone.utc),
            }
            collection.insert_one(document)
            return redirect(url_for("success"))
        except (PyMongoError, ValueError) as exc:
            error = f"Database submission failed: {str(exc)}"
            return render_template("index.html", error=error, form_data=form_data), 500

    return render_template("index.html", error=error, form_data=form_data)


@app.route("/success", methods=["GET"])
def success():
    return render_template("success.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=Config.PORT, debug=Config.DEBUG)