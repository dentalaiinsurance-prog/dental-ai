from fastapi import APIRouter
from pydantic import BaseModel
from typing import List, Dict, Any
import uuid

from rules_model import get_all_rules, add_rule, update_rule, delete_rule

router = APIRouter()


class ConditionModel(BaseModel):
    field: str
    op: str
    value: str


class ActionModel(BaseModel):
    level: str
    message: str


class RuleModel(BaseModel):
    id: str | None = None
    name: str
    insurer: str = "ANY"
    category: str = "GENERAL"
    priority: int = 0
    enabled: bool = True
    conditions: List[ConditionModel]
    actions: List[ActionModel]


@router.get("/rules/admin/list")
def list_rules():
    return {"rules": get_all_rules()}


@router.post("/rules/admin/add")
def add_rule_endpoint(rule: RuleModel):
    data: Dict[str, Any] = rule.dict()
    if not data.get("id"):
        data["id"] = uuid.uuid4().hex
    add_rule(data)
    return {"status": "ok", "id": data["id"]}


@router.post("/rules/admin/update/{rule_id}")
def update_rule_endpoint(rule_id: str, rule: RuleModel):
    data: Dict[str, Any] = rule.dict()
    data["id"] = rule_id
    ok = update_rule(rule_id, data)
    return {"status": "ok" if ok else "not_found"}


@router.delete("/rules/admin/delete/{rule_id}")
def delete_rule_endpoint(rule_id: str):
    ok = delete_rule(rule_id)
    return {"status": "ok" if ok else "not_found"}
