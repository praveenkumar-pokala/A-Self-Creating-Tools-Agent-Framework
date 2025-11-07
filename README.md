# Self Creating Tools Agent

An experimental agentic system that can **create its own tools at runtime** and then use them to execute the user's intent.

Instead of giving the model a fixed toolbox, we give it one powerful primitive:

> You are allowed to write and run Python code inside a sandbox. Use that power to create new tools when needed, then call them to solve the task.

This repository shows how to build that pattern in a way that is:
- Architecturally clean
- Reasonably safe by design
- Thought provoking for people who design intelligent systems

---
