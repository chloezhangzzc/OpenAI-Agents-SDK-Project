"""
Base agent definitions and utilities
"""

from agents import Agent


class BaseAgent:
    """Base class for all agents in the system"""
    
    @staticmethod
    def create_agent(name: str, instructions: str, model: str = "gpt-4o-mini", **kwargs):
        """Create a basic agent with standard configuration"""
        return Agent(
            name=name,
            instructions=instructions,
            model=model,
            **kwargs
        )

