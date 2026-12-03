from flask import Flask, request
from datetime import datetime

from database.db_manager import DatabaseManager
from services.tracker_service import TrackerService


app = Flask(__name__)

app.config["JSON_SORT_KEYS"] = False

db = DatabaseManager()

db.create_tables()

tracker = TrackerService(db)


@app.route("/")
def home():

    return "VisitorLens API Running"


@app.route("/track")
def track():

    page_name = request.args.get(
        "page",
        "Home"
    )

    print(
        "Visitor:",
        request.remote_addr,
        "Page:",
        page_name
    )

    tracker.track_visit(
        page_name,
        request.remote_addr,
        datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )
    )

    return "Visitor Tracked"