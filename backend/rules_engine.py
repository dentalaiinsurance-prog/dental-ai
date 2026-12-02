from typing import Dict, Any, List
from rules_model import get_all_rules


def evaluate_rules(parsed: Dict[str, Any]) -> List[Dict[str, Any]]:
    """
    Evaluate dynamic rules from storage against parsed claim.
    Each rule:
    {
      "id": str,
      "name": str,
      "insurer": str | "ANY",
      "category": str,
      "priority": int,
      "enabled": bool,
      "conditions": [
        {"field": "procedure_code", "op": "starts_with", "value": "D8"},
        ...
      ],
      "actions": [
        {"level": "error|warning|info", "message": "text"}
      ]
    }
    """
    rules = get_all_rules()
    results: List[Dict[str, Any]] = []

    insurer = parsed.get("insurer", "ANY")

    for rule in rules:
        if not rule.get("enabled", True):
            continue

        target_insurer = rule.get("insurer", "ANY")
        if target_insurer != "ANY" and target_insurer != insurer:
            continue

        if not _conditions_match(rule.get("conditions", []), parsed):
            continue

        for action in rule.get("actions", []):
            results.append({
                "rule": rule.get("name", rule.get("id")),
                "priority": rule.get("priority", 0),
                "level": action.get("level", "info"),
                "message": action.get("message", "")
            })

    results.sort(key=lambda r: r["priority"], reverse=True)
    return results


def _conditions_match(conditions: List[Dict[str, Any]], parsed: Dict[str, Any]) -> bool:
    for c in conditions:
        field = c.get("field")
        op = c.get("op")
        value = c.get("value")

        actual = parsed.get(field)

        if op == "equals":
            if str(actual) != str(value):
                return False
        elif op == "not_equals":
            if str(actual) == str(value):
                return False
        elif op == "starts_with":
            if not str(actual).startswith(str(value)):
                return False
        elif op == "contains":
            if str(value) not in str(actual):
                return False
        elif op == "greater_than":
            try:
                if float(actual) <= float(value):
                    return False
            except:
                return False
        elif op == "less_than":
            try:
                if float(actual) >= float(value):
                    return False
            except:
                return False
        else:
            continue

    return True
