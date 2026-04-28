from pathlib import Path
from datetime import datetime


def read_task(task_path: str) -> str:
    path = Path(task_path)
    if not path.exists():
        raise FileNotFoundError(f"Task file not found: {task_path}")
    return path.read_text(encoding="utf-8")


def generate_plan(task: str) -> list[str]:
    return [
        "Understand the task requirements",
        "Inspect repository structure",
        "Identify files related to the task",
        "Execute a simulated tool workflow",
        "Evaluate the final result",
    ]


def run_plan(plan: list[str]) -> list[str]:
    results = []
    for index, step in enumerate(plan, start=1):
        results.append(f"[Step {index}] {step} -> success")
    return results


def evaluate(results: list[str]) -> str:
    success_count = sum("success" in item for item in results)
    score = round(success_count / len(results) * 10, 1)
    return f"Quality score: {score}/10"


def save_log(task: str, plan: list[str], results: list[str], evaluation: str) -> Path:
    log_dir = Path("logs")
    log_dir.mkdir(exist_ok=True)

    log_path = log_dir / "demo_run.md"
    content = f"""# Demo Run Log

## Timestamp

{datetime.utcnow().isoformat()}Z

## Task

{task}

## Plan

{chr(10).join(f"- {step}" for step in plan)}

## Execution Results

{chr(10).join(f"- {result}" for result in results)}

## Evaluation

{evaluation}
"""
    log_path.write_text(content, encoding="utf-8")
    return log_path


def main() -> None:
    import sys

    task_path = sys.argv[1] if len(sys.argv) > 1 else "tasks/sample_task.md"

    task = read_task(task_path)
    plan = generate_plan(task)
    results = run_plan(plan)
    evaluation = evaluate(results)
    log_path = save_log(task, plan, results, evaluation)

    print(f"[Task] Loaded task: {task_path}")
    print(f"[Planner] Generated {len(plan)} steps")
    for result in results:
        print(result)
    print(f"[Evaluator] {evaluation}")
    print(f"[Log] Saved execution log to {log_path}")


if __name__ == "__main__":
    main()