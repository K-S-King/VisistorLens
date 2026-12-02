"""get_total_visits()

get_projects_visits()

get_top_page()

get_today_visits()

get_unique_visitors()"""



class StatsService:

    def __init__(self, database_manager):

        self.database_manager = database_manager

    def get_total_visits(self):

        return self.database_manager.get_total_visits()

    def get_all_visits(self):

        return self.database_manager.get_all_visits()




    def get_unique_visits(self):

        return self.database_manager.get_unique_visit()