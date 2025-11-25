class TaskPlannerAgent:
    def __init__(self, memory_bank):
        self.memory = memory_bank


    def detect_intent(self, text: str) -> str:
        t = text.lower()
        if 'profile' in t or 'prefer' in t:
            return 'profile_update'
        if 'find' in t or 'near' in t or 'hospital' in t:
            return 'navigation'
        if 'fill' in t or 'form' in t:
            return 'task_plan'
        return 'chat'


    def plan_tasks(self, user_id: str, text: str):
        # simple stub
        return {"plan": ["Step 1: collect name", "Step 2: collect dob"]}
