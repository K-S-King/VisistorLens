import tkinter as tk



class Dashboard:
    def __init__(self, stats_service):
        self.stats_service = stats_service
        self.root = tk.Tk()
        self.root.title("VisitorLens")
        self.root.geometry("400x400")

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

        self.total_visits_label.pack(pady=5)

        self.projects_label = tk.Label(
            self.root,
            text="Projects: 0",
            font=("Arial", 12)
        )

        self.projects_label.pack(pady=5)

        self.resume_label = tk.Label(
            self.root,
            text="Resume: 0",
            font=("Arial", 12)
        )

        self.resume_label.pack(pady=5)

        self.contact_label = tk.Label(
            self.root,
            text="Contact: 0",
            font=("Arial", 12)
        )
        self.contact_label.pack(pady=5)
        self.load_stats()



    def load_stats(self):
        total_visits = (
            self.stats_service.get_total_visits()
        )
        projects = (
            self.stats_service.get_page_visits(
                "Projects"
            )
        )
        resume = (
            self.stats_service.get_page_visits(
                "Resume"
            )
        )
        contact = (
            self.stats_service.get_page_visits(
                "Contact"
            )
        )
        self.total_visits_label.config(
            text=f"Total Visits: {total_visits}"
        )
        self.projects_label.config(
            text=f"Projects: {projects}"
        )
        self.resume_label.config(
            text=f"Resume: {resume}"
        )
        self.contact_label.config(
            text=f"Contact: {contact}"
        )



    def start(self):
        self.root.mainloop()


        
    # def load_stats(self):
    #     total_visits = (
    #         self.stats_service.get_total_visits()
    #     )
    #     self.total_visits_label.config(
    #         text=f"Total Visits: {total_visits}"
    #     )
    # def start(self):
    #     self.root.mainloop()