"""Task Definition"""
from dataclasses import dataclass
from typing import List, Optional

@dataclass
class Task:
    id: str
    name: str
    description: str
    dependencies: List[str] = []
    status: str = "pending"
    
@dataclass
class TaskPlan:
    tasks: List[Task]
    goal: str
    
    def get_ready_tasks(self):
        return [t for t in self.tasks 
                if t.status == "pending" 
                and all(d in [tt.id for tt in self.tasks if tt.status == "completed"] 
                        for d in t.dependencies)]
