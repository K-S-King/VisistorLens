import tkinter as tk


class Dashboard:

    def __init__(self, stats_service):

        self.stats_service = stats_service

        self.root = tk.Tk()

        self.root.title("VisitorLens")

        self.root.geometry("400x300")

        self.title_label = tk.Label(
            self.root,
            text="VisitorLens",
            font=("Arial", 18, "bold")
        )

        self.title_label.pack(pady=20)

        self.total_visits_label = tk.Label(
            self.root,
            text="Total Visits: 0",
            font=("Arial", 14)
        )

        self.total_visits_label.pack(pady=10)

        self.load_stats()

    def load_stats(self):

        total_visits = (
            self.stats_service.get_total_visits()
        )

        self.total_visits_label.config(
            text=f"Total Visits: {total_visits}"
        )

    def start(self):

        self.root.mainloop()