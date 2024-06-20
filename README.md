# Agent Planner

Task planning and execution module for AI agents.

## Features
- Task decomposition via LLM
- Dependency management
- Cycle detection
- Priority scheduling
- Mermaid graph visualization

## Usage
```python
from agent_planner import TaskDecomposer, TaskPlan

decomposer = TaskDecomposer(llm_client)
subtasks = decomposer.decompose("Build a web application")

plan = TaskPlan(tasks=subtasks, goal="Build web app")
validator = PlanValidator()
valid, errors = validator.validate(plan)
```

## Task Flow
```
Goal -> Decomposer -> Tasks -> Validator -> Scheduler -> Executor
```
