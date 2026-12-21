"""Perception layer stub — intake for text, structured data, and future multimodal.
Local-first. Staging candidate.
"""
from typing import Any

def perceive(input_data: Any, modality: str = "text") -> dict:
    if modality == "text" and isinstance(input_data, str):
        return {
            "modality": "text",
            "summary": input_data[:200],
            "length": len(input_data),
            "ready_for_brain": True
        }
    return {"modality": modality, "ready_for_brain": False, "reason": "unsupported"}
