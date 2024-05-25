"""Planner Tests"""
import unittest
from src.planner.task import Task, TaskPlan

class TestTask(unittest.TestCase):
    def test_task_creation(self):
        task = Task(id="1", name="test", description="Test task")
        self.assertEqual(task.status, "pending")

class TestPlan(unittest.TestCase):
    def test_ready_tasks(self):
        t1 = Task(id="1", name="a", description="a")
        t2 = Task(id="2", name="b", description="b", dependencies=["1"])
        plan = TaskPlan(tasks=[t1, t2], goal="test")
        ready = plan.get_ready_tasks()
        self.assertEqual(len(ready), 1)
