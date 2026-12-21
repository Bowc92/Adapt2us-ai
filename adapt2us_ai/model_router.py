"""Model router — routes tasks to appropriate models inside budget and approval caps.
Local-first default. Explicit opt-in for remote. Staging candidate.
"""
from enum import Enum

class ModelTier(Enum):
    LOCAL = "local"
    FAST_OPEN = "fast-open"
    FRONTIER = "frontier"

class ModelRouter:
    """Configuration is constructor-driven and per-call.

    - budget_credits: hard ceiling for the router instance (default 100.0).
    - prefer_local: when True (default), always choose local unless overridden by task type.
    - max_cost: upper bound considered for a single selection; checked against remaining budget.
    - task_type: "private" / "low-cost" → local; "fast" / "draft" → fast-open; else frontier.
    """
    def __init__(self, budget_credits: float = 100.0):
        self.budget = budget_credits
        self.spent = 0.0

    def select(self, task_type: str, prefer_local: bool = True, max_cost: float = 1.0) -> dict:
        if self.spent + max_cost > self.budget:
            return {"allowed": False, "reason": "budget-exceeded", "remaining": self.budget - self.spent}
        if prefer_local or task_type in ("private", "low-cost"):
            return {
                "allowed": True,
                "tier": ModelTier.LOCAL.value,
                "provider": "lemonade-or-ollama",
                "estimated_cost": 0.0,
                "reason": "local-first"
            }
        if task_type in ("fast", "draft"):
            return {
                "allowed": True,
                "tier": ModelTier.FAST_OPEN.value,
                "provider": "deepseek-or-kimi",
                "estimated_cost": 0.1,
                "reason": "fast-open"
            }
        return {
            "allowed": True,
            "tier": ModelTier.FRONTIER.value,
            "provider": "openai-claude-gemini",
            "estimated_cost": max_cost,
            "reason": "frontier"
        }

    def record_spend(self, cost: float) -> float:
        self.spent += cost
        return self.spent

    def remaining(self) -> float:
        return max(0.0, self.budget - self.spent)
