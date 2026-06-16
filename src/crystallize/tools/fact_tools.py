"""Intended fact tool names and schemas.

remember_facts(FactWrite)
recall_facts(FactSearch)
forget_facts(FactDelete)
"""

from __future__ import annotations


def remember_facts(*args, **kwargs):
    raise NotImplementedError("Fact tools are scaffolded in this pass.")


def recall_facts(*args, **kwargs):
    raise NotImplementedError("Fact tools are scaffolded in this pass.")


def forget_facts(*args, **kwargs):
    raise NotImplementedError("Fact tools are scaffolded in this pass.")
