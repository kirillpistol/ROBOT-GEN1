"""Validate role configurations against a fixed synthetic inventory lab.

No hardware, robot drivers, external endpoints, or model execution are present.
A role can restrict the fixed demo operations; it cannot add operations.
"""
from dataclasses import dataclass
from typing import Any

OPERATIONS = frozenset({"count", "inspect", "classify"})
ITEMS = (
    {"id": "sample-01", "color": "blue", "category": "cube", "condition": "ok"},
    {"id": "sample-02", "color": "amber", "category": "sphere", "condition": "review"},
    {"id": "sample-03", "color": "blue", "category": "cube", "condition": "ok"},
)
DEFAULT_ROLE = {
    "name": "Laboratory assistant",
    "allowed_operations": ["count", "inspect", "classify"],
    "require_review": ["inspect"],
}
class RoleError(ValueError):
    pass

@dataclass(frozen=True)
class Role:
    name: str
    allowed_operations: frozenset[str]
    require_review: frozenset[str]

    @classmethod
    def load(cls, data: Any) -> "Role":
        fields = {"name", "allowed_operations", "require_review"}
        if not isinstance(data, dict) or set(data) != fields:
            raise RoleError("Role must contain exactly name, allowed_operations and require_review.")
        name = data["name"]
        if not isinstance(name, str) or not name.strip() or len(name) > 80:
            raise RoleError("Role name must contain 1–80 characters.")
        def operations(key: str) -> frozenset[str]:
            value = data[key]
            if not isinstance(value, list) or not all(isinstance(v, str) for v in value):
                raise RoleError(f"{key} must be a list of operation names.")
            result = frozenset(value)
            if not result <= OPERATIONS or len(value) != len(result):
                raise RoleError(f"{key} contains an unsupported or duplicate operation.")
            return result
        allowed, review = operations("allowed_operations"), operations("require_review")
        if not review <= allowed:
            raise RoleError("Review requirements must be a subset of allowed operations.")
        return cls(name.strip(), allowed, review)

def evaluate(role: Role, operation: str, *, review_checked: bool = False) -> dict:
    """Evaluate one read-only synthetic operation. Never makes a physical command."""
    if not isinstance(role, Role):
        raise RoleError("Expected a validated role.")
    if type(review_checked) is not bool:
        raise RoleError("review_checked must be a boolean.")
    if not isinstance(operation, str) or operation not in OPERATIONS:
        return {"status": "blocked", "reason": "Unknown demo operation"}
    if operation not in role.allowed_operations:
        return {"status": "blocked", "reason": "Operation not permitted by role"}
    if operation in role.require_review and not review_checked:
        return {"status": "review_required", "reason": "Local demo review not checked"}
    if operation == "count":
        result = {"total": len(ITEMS)}
    elif operation == "inspect":
        result = {"items": [dict(item) for item in ITEMS]}
    else:
        result = {"counts_by_category": {
            category: sum(item["category"] == category for item in ITEMS)
            for category in sorted({item["category"] for item in ITEMS})
        }}
    return {"status": "completed", "result": result}
