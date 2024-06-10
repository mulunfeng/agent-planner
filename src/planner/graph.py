"""Task Dependency Graph"""
class TaskGraph:
    def __init__(self):
        self.nodes = {}
        self.edges = defaultdict(list)
    
    def add_task(self, task):
        self.nodes[task.id] = task
    
    def add_dependency(self, from_id, to_id):
        self.edges[from_id].append(to_id)
    
    def visualize(self):
        lines = ["graph TD"]
        for task_id, deps in self.edges.items():
            for dep in deps:
                lines.append(f"    {dep} --> {task_id}")
        return "\n".join(lines)
