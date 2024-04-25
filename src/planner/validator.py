"""Plan Validation"""
class PlanValidator:
    def validate(self, plan):
        errors = []
        
        # Check for circular dependencies
        for task in plan.tasks:
            if self._has_cycle(task, plan):
                errors.append(f"Circular dependency in task {task.id}")
        
        # Check all dependencies exist
        all_ids = [t.id for t in plan.tasks]
        for task in plan.tasks:
            for dep in task.dependencies:
                if dep not in all_ids:
                    errors.append(f"Task {task.id} depends on non-existent task {dep}")
        
        return len(errors) == 0, errors
    
    def _has_cycle(self, task, plan, visited=None):
        if visited is None:
            visited = set()
        if task.id in visited:
            return True
        visited.add(task.id)
        for dep_id in task.dependencies:
            dep_task = next((t for t in plan.tasks if t.id == dep_id), None)
            if dep_task and self._has_cycle(dep_task, plan, visited):
                return True
        return False
