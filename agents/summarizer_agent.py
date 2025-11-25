# lightweight summarizer / reply agent
class SummarizerAgent:
    def __init__(self):
        pass


    def reply(self, query: str, history):
        # combine top memory into reply
        if history:
            top = history[0][0]
            return f"Based on your history: {top}. I understand: {query}" 
        return "Sorry, I don't have enough info yet. Can you tell me more?"

