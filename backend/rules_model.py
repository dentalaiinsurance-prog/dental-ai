import os
import json
from typing import List, Dict, Any

RULES_DIR = "rules"
os.makedirs(RULES_DIR, exist_ok=True)

RULES_FILE = os.path.join(RULES_DIR, "rules.json")


def _load_rules_raw() -> Dict[str, Any]:
    if not os.path.exists(RULES_FILE):
        return {"rules": []}
    with open(RULES_FILE, "r") as f:
        return json.load(f)


def _save_rules_raw(data: Dict[str, Any]) -> None:
    with open(RULES_FILE, "w") as f:
        json.dump(data, f, indent=2)


def get_all_rules() -> List[Dict[str, Any]]:
    return _load_rules_raw().get("rules", [])


def save_all_rules(rules: List[Dict[str, Any]]) -> None:
    _save_rules_raw({"rules": rules})


def add_rule(rule: Dict[str, Any]) -> None:
    rules = get_all_rules()
    rules.append(rule)
    save_all_rules(rules)


def update_rule(rule_id: str, updated: Dict[str, Any]) -> bool:
    rules = get_all_rules()
    changed = False
    for i, r in enumerate(rules):
        if r.get("id") == rule_id:
            rules[i] = updated
            changed = True
            break
    if changed:
        save_all_rules(rules)
    return changed


def delete_rule(rule_id: str) -> bool:
    rules = get_all_rules()
    new_rules = [r for r in rules if r.get("id") != rule_id]
    if len(new_rules) == len(rules):
        return False
    save_all_rules(new_rules)
    return True
