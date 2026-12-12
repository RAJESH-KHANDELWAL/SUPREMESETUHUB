"""Deterministic execution-plan contract for Google ENGINE."""
from dataclasses import dataclass

@dataclass(frozen=True)
class ExecutionPlan:
    operation: str
    steps: tuple[str, ...]

def build_plan(operation: str, steps: tuple[str, ...]) -> ExecutionPlan:
    if not operation.strip() or not steps or any(not step.strip() for step in steps):
        raise ValueError("VALID_OPERATION_AND_NONEMPTY_STEPS_REQUIRED")
    return ExecutionPlan(operation=operation, steps=steps)
