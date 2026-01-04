"""
Sales service for email automation
"""

import asyncio
from agents import Runner, trace
from ..agents.sales_agents import SalesAgent, SalesManagerAgent


class SalesService:
    """Service for managing sales email workflows"""
    
    def __init__(self, model: str = "gpt-4o-mini"):
        self.model = model
        self.sales_manager = SalesManagerAgent(use_handoffs=True, model=model)
    
    async def generate_and_send_email(self, message: str):
        """Generate and send a sales email"""
        with trace("Sales Email Generation"):
            result = await Runner.run(self.sales_manager.agent, message)
            return result.final_output
    
    async def generate_multiple_emails(self, message: str, styles: list[str] = None):
        """Generate multiple email variations in parallel"""
        if styles is None:
            styles = ["professional", "engaging", "concise"]
        
        agents = [SalesAgent(style, self.model).agent for style in styles]
        
        with trace("Parallel Email Generation"):
            results = await asyncio.gather(
                *[Runner.run(agent, message) for agent in agents]
            )
        
        return [result.final_output for result in results]
    
    async def select_best_email(self, message: str):
        """Generate multiple emails and select the best one"""
        from agents import Agent
        
        # Generate emails
        emails = await self.generate_multiple_emails(message)
        
        # Create selector agent
        selector = Agent(
            name="Email Selector",
            instructions=(
                "You pick the best cold sales email from the given options. "
                "Imagine you are a customer and pick the one you are most likely to respond to. "
                "Do not give an explanation; reply with the selected email only."
            ),
            model=self.model,
        )
        
        emails_text = "Cold sales emails:\n\n" + "\n\nEmail:\n\n".join(emails)
        result = await Runner.run(selector, emails_text)
        
        return result.final_output

