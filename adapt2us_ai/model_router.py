"""Model router — routes tasks to appropriate models inside budget and approval caps.
Local-first default. Explicit opt-in for remote. Staging candidate.
"""
from enum import Enum
from typing import Optional

class ModelTier(Enum):
    LOCAL = "local"
    FAST_OPEN = "fast-open"
    FRONTIER = "frontier"

class ModelRouter:
    def __init__(self, budget_credits: float = 100.0):
        self.budget = budget_credits
        self.spent = 0.0

    def select(self, task_type: str, prefer_local: bool = True, max_cost: float = 1.0) -> dict:
        if self.spent + max_cost > self.budget:
            return {"allowed": False, "reason": "budget-exceeded"}
        if prefer_local or task_type in ("private", "low-cost"):
            return {"allowed": True, "tier": ModelTier.LOCAL, "provider": "lemonade-or-ollama", "estimated_cost": 0.0}
        if task_type in ("fast", "draft"):
            return {"allowed": True, "tier": ModelTier.FAST_OPEN, "provider": "deepseek-or-kimi", "estimated_cost": 0.1}
        return {"allowed": True, "tier": ModelTier.FRONTIER, "provider": "openai-claude-gemini", "estimated_cost": max_cost}

    def record_spend(self, cost: float):
        self.spent += cost
        return self.spent
