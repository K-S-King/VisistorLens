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


@app.route("/unique_visitor")
def unique_visitors():

    tracker.track_visit(
        "unique",request.remote_addr,"flaskvisit")
    return "one unique visitor"

@app.route("/track")
def track():

    # tracker.track_visit(
    #     "Home",
    #     "127.0.0.1",
    #     "Flask Visit"
    # )
    tracker.track_visit(
        "Home",
        request.remote_addr,
        "Flask Visit"
)

    
    return "Visitor Tracked"