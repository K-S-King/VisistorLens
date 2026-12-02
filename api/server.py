

from flask import Flask, request

from database.db_manager import DatabaseManager
from services.tracker_service import TrackerService


app = Flask(__name__)

db = DatabaseManager()

db.create_tables()

tracker = TrackerService(db)


@app.route("/")
def home():

    return "VisitorLens API Running"


@app.route("/track")
def track():

    print(
        "Visitor:",
        request.remote_addr
    )


    # tracker.track_visit(
    #     "Home",
    #     "127.0.0.1",
    #     "Flask Visit"
    # )
    # tracker.track_visit(


    tracker.track_visit(
        "Home",
        request.remote_addr,
        "Flask Visit"
    )

    return "Visitor Tracked"