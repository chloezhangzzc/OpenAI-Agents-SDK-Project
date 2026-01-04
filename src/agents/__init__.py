"""
Agent definitions for the OpenAI Agents Project
"""

from .base_agents import BaseAgent
from .sales_agents import SalesAgent, SalesManagerAgent, EmailManagerAgent
from .research_agents import PlannerAgent, SearchAgent, WriterAgent, EmailAgent

__all__ = [
    "BaseAgent",
    "SalesAgent",
    "SalesManagerAgent",
    "EmailManagerAgent",
    "PlannerAgent",
    "SearchAgent",
    "WriterAgent",
    "EmailAgent",
]

