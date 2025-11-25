class DisabilityProfileAgent:
    def __init__(self, memory_bank):
        self.memory = memory_bank


    def update_profile(self, user_id: str, text: str):
        self.memory.add_memory(user_id, f"PROFILE: {text}")
        return "Accessibility preferences updated."


    def get_profile(self, user_id: str):
        # naive: search profile memories
        res = self.memory.search(user_id, 'PROFILE', top_k=10)
        return res
    
    