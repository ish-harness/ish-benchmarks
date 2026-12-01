"""Build ISH's native workflow with its Blackboard context enabled."""

from __future__ import annotations
from typing import Any
from ish_workflow import build_workflow as _build_workflow


def build_workflow(ctx: dict[str, Any]):
    return _build_workflow(ctx, blackboard=True)
