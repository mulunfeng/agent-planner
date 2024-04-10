"""Plan Executor"""
class PlanExecutor:
    def __init__(self, agent):
        self.agent = agent
    
    def execute_plan(self, plan):
        results = []
        while plan.get_ready_tasks():
            for task in plan.get_ready_tasks():
                result = self.agent.run(task.description)
                task.status = "completed"
                results.append({"task": task.id, "result": result})
        return results
