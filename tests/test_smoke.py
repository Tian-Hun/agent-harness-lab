from agent_harness_lab.main import evaluate, generate_plan


def test_generate_plan_returns_steps() -> None:
    plan = generate_plan("Inspect this repository")
    assert len(plan) > 0


def test_evaluate_returns_quality_score() -> None:
    result = evaluate(["[Step 1] test -> success"])
    assert "Quality score" in result