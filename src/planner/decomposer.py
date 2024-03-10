"""Task Decomposition"""
class TaskDecomposer:
    def __init__(self, llm_client):
        self.llm = llm_client
    
    def decompose(self, goal: str) -> list:
        prompt = f"Decompose this goal into subtasks: {goal}"
        response = self.llm.chat([{"role": "user", "content": prompt}])
        return self._parse_tasks(response)
    
    def _parse_tasks(self, response):
        # Parse LLM response into task list
        tasks = []
        for line in response.split("\n"):
            if line.startswith("- "):
                tasks.append(line[2:])
        return tasks
