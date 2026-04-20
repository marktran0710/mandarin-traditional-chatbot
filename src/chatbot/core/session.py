class Session:
    def __init__(self, user_id):
        self.user_id = user_id
        self.session_data = {}
        self.active = False

    def initiate(self):
        self.active = True
        self.session_data = {
            'user_id': self.user_id,
            'start_time': self.get_current_time(),
            'lessons_completed': 0
        }

    def end(self):
        self.active = False
        self.session_data['end_time'] = self.get_current_time()

    def get_session_data(self):
        return self.session_data

    def get_current_time(self):
        from datetime import datetime
        return datetime.now().isoformat()