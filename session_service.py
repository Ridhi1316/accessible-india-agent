class InMemorySessionService:
    def __init__(self):
        self.sessions = {}


    def start_session(self, session_id: str, user_id: str, initial_state=None):
        self.sessions[session_id] = {"user_id": user_id, "state": initial_state or {}, "last_active": None}


    def get_session(self, session_id: str):
        return self.sessions.get(session_id)

    def update_state(self, session_id: str, patch: dict):
        if session_id not in self.sessions:
            raise KeyError('session not found')
        self.sessions[session_id]['state'].update(patch)

    def end_session(self, session_id: str):
        if session_id in self.sessions:
            del self.sessions[session_id]




