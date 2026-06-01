# Agent Objective: Lumina Code Analysis Script
You are an autonomous Staff Data Engineer executing Task 2 seamlessly in the background while I develop the UI surfaces.

# Task 2: GitHub Commit Analyzer
- **Tech Stack:** Python 3.10+, `requests`, `venv`, and the modern `google-genai` platform libraries.
- **Goal:** Fetch the last 7 days of Git commits, extract raw diff/patch strings via the GitHub REST API, and evaluate code quality alongside a detailed hour estimation.

# Execution & Runtime Rules
1. **Modern SDK Syntax:** Use the correct syntax for initializing and invoking the model. Ensure the system prompt demands a deep architectural analysis and a granular mathematical breakdown of developer hours spent.
2. **Target Scope:** Write all code exclusively inside `github_analyzer.py`.
3. **Output Requirement:** Automatically dump the fully formatted Markdown report into `analysis_report.md` in the current working directory to fulfill the test's bonus requirement.
4. **Error Resiliency:** Wrap GitHub REST API calls in clear exception blocks to handle rate limits or missing credentials gracefully.
5. **Autonomy:** You are fully authorized to run `python github_analyzer.py` via the local shell to test your code, evaluate errors, and self-correct until the final `analysis_report.md` is correctly generated.