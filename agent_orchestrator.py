from agents.disability_profile_agent import DisabilityProfileAgent
from agents.task_planner_agent import TaskPlannerAgent
from agents.navigation_assistant_agent import NavigationAssistantAgent
from agents.summarizer_agent import SummarizerAgent
from memory_bank import MemoryBank
from session_service import InMemorySessionService

class AgentOrchestrator:
    def __init__(self):
        self.memory = MemoryBank()
        self.session = InMemorySessionService()

        self.profile_agent = DisabilityProfileAgent(self.memory)
        self.task_agent = TaskPlannerAgent(self.memory)
        self.nav_agent = NavigationAssistantAgent(self.memory)
        self.sum_agent = SummarizerAgent()

    def process(self, user_id: str, session_id: str, query: str):
        self.memory.add_memory(user_id, query)

        intent = self.task_agent.detect_intent(query)

        if intent == "profile_update":
            return self.profile_agent.update_profile(user_id, query)

        elif intent == "navigation":
            return self.nav_agent.find_routes(user_id, query)

        elif intent == "task_plan":
            return self.task_agent.plan_tasks(user_id, query)

        else:
            history = self.memory.search(user_id, query)
            return self.sum_agent.reply(query, history)





