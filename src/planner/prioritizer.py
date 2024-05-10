"""Task Prioritization"""
class TaskPrioritizer:
    def prioritize(self, tasks):
        scored = []
        for task in tasks:
            score = self._calculate_priority(task)
            scored.append((task, score))
        return [t for t, s in sorted(scored, key=lambda x: -x[1])]
    
    def _calculate_priority(self, task):
        score = 0
        if task.get("urgent"):
            score += 10
        if task.get("important"):
            score += 5
        score -= len(task.get("dependencies", []))
        return score
