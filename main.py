# from models.visit import Visit

# from database.db_manager import DatabaseManager
# from services.tracker_service import TrackerService
# from services.stats_service import StatsService




from database.db_manager import DatabaseManager
from services.stats_service import StatsService
from ui.dashboard import Dashboard


db = DatabaseManager()
db.create_tables()
stats = StatsService(db)
dashboard = Dashboard(stats)

print(
    "Projects:",
    stats.get_page_visits(
        "Projects"
    )
)
print(
    "Resume:",
    stats.get_page_visits(
        "Resume"
    )
)
print(
    "Contact:",
    stats.get_page_visits(
        "Contact"
    )
)
dashboard.start()




# visit = Visit (
#     "projects",
#     "127.0.0.1",
#     "30-11-2026 11:30 PM"
# )

# db = DatabaseManager() #creates data/visitos.db is doesnt exist
# print("Database connected")

# db.create_tables()
# db.add_visit(visit), print("visit added")

# print(visit.page_name)
# print(visit.visit_time)
# print(visit.visitor_ip)

# all_visits = db.get_all_visits()

# print(all_visits)

# print("\nTotal Visits:")
# print(db.get_total_visits())

# tracker = TrackerService(db)

# stats = StatsService(db)
# print("---------")
# tracker.track_visit(
#     "Projects",
#     "127.0.0.1",
#     "30-11-2026 11:30 PM"
# )

# print(
#     "Total Visits:",
#     stats.get_total_visits()
# )


# # print("unique_visitors_",
# #       stats.get_unique_visit())

# from ui.dashboard import Dashboard





# dashboard = Dashboard(stats)

# dashboard.start()

# from database.db_manager import DatabaseManager
# from services.stats_service import StatsService
# from ui.dashboard import Dashboard


# db = DatabaseManager()

# db.create_tables()

# stats = StatsService(db)

# dashboard = Dashboard(stats)

# dashboard.start()


