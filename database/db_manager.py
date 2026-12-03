"""
sqlite3 
-------
Visit ID
Page Name
Visitor IP
Visit Time
"""
import sqlite3


class DatabaseManager:

    def __init__(self):

        self.connection = sqlite3.connect(
            "data/visitorlens.db",
            check_same_thread=False
        )

        self.cursor = self.connection.cursor()

    def create_tables(self):

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS visits(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                page_name TEXT,
                visitor_ip TEXT,
                visit_time TEXT
            )
        """)

        self.connection.commit()

    def add_visit(self, visit):

        self.cursor.execute("""
            INSERT INTO visits(
                page_name,
                visitor_ip,
                visit_time
            )
            VALUES(
                ?, ?, ?
            )
        """, (
            visit.page_name,
            visit.visitor_ip,
            visit.visit_time
        ))

        self.connection.commit()

    def get_all_visits(self):

        self.cursor.execute("""
            SELECT * FROM visits
        """)

        return self.cursor.fetchall()

    def get_total_visits(self):

        self.cursor.execute("""
            SELECT COUNT(*)
            FROM visits
        """)
        return self.cursor.fetchone()[0]
    def get_page_visits(self, page_name):

        self.cursor.execute("""
            SELECT COUNT(*)
            FROM visits
            WHERE page_name = ?
        """, (page_name,))

        return self.cursor.fetchone()[0]

        # return self.cursor.fetchone()[0]