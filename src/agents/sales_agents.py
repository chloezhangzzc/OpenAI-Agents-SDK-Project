"""
Sales agents for email automation
"""

from agents import Agent
from ..utils.email_tools import send_html_email


class SalesAgent:
    """Base sales agent with different styles"""
    
    STYLES = {
        "professional": (
            "You are a sales agent working for ComplAI, "
            "a company that provides a SaaS tool for ensuring SOC2 compliance and preparing for audits, powered by AI. "
            "You write professional, serious cold emails."
        ),
        "engaging": (
            "You are a humorous, engaging sales agent working for ComplAI, "
            "a company that provides a SaaS tool for ensuring SOC2 compliance and preparing for audits, powered by AI. "
            "You write witty, engaging cold emails that are likely to get a response."
        ),
        "concise": (
            "You are a busy sales agent working for ComplAI, "
            "a company that provides a SaaS tool for ensuring SOC2 compliance and preparing for audits, powered by AI. "
            "You write concise, to the point cold emails."
        ),
    }
    
    def __init__(self, style: str = "professional", model: str = "gpt-4o-mini"):
        if style not in self.STYLES:
            raise ValueError(f"Style must be one of {list(self.STYLES.keys())}")
        
        self.style = style
        self.agent = Agent(
            name=f"{style.capitalize()} Sales Agent",
            instructions=self.STYLES[style],
            model=model,
        )


class EmailManagerAgent:
    """Agent that formats and sends emails"""
    
    def __init__(self, model: str = "gpt-4o-mini"):
        # Subject writer agent
        subject_writer = Agent(
            name="Email subject writer",
            instructions=(
                "You can write a subject for a cold sales email. "
                "You are given a message and you need to write a subject for an email that is likely to get a response."
            ),
            model=model,
        )
        
        # HTML converter agent
        html_converter = Agent(
            name="HTML email body converter",
            instructions=(
                "You can convert a text email body to an HTML email body. "
                "You are given a text email body which might have some markdown "
                "and you need to convert it to an HTML email body with simple, clear, compelling layout and design."
            ),
            model=model,
        )
        
        # Convert to tools
        subject_tool = subject_writer.as_tool(
            tool_name="subject_writer",
            tool_description="Write a subject for a cold sales email"
        )
        html_tool = html_converter.as_tool(
            tool_name="html_converter",
            tool_description="Convert a text email body to an HTML email body"
        )
        
        self.agent = Agent(
            name="Email Manager",
            instructions=(
                "You are an email formatter and sender. You receive the body of an email to be sent. "
                "You first use the subject_writer tool to write a subject for the email, "
                "then use the html_converter tool to convert the body to HTML. "
                "Finally, you use the send_html_email tool to send the email with the subject and HTML body."
            ),
            tools=[subject_tool, html_tool, send_html_email],
            model=model,
            handoff_description="Convert an email to HTML and send it",
        )


class SalesManagerAgent:
    """Manager agent that coordinates sales email generation"""
    
    def __init__(self, use_handoffs: bool = True, model: str = "gpt-4o-mini"):
        # Create sales agents
        sales_agent1 = SalesAgent("professional", model).agent
        sales_agent2 = SalesAgent("engaging", model).agent
        sales_agent3 = SalesAgent("concise", model).agent
        
        # Convert to tools
        description = "Write a cold sales email"
        tool1 = sales_agent1.as_tool(tool_name="sales_agent1", tool_description=description)
        tool2 = sales_agent2.as_tool(tool_name="sales_agent2", tool_description=description)
        tool3 = sales_agent3.as_tool(tool_name="sales_agent3", tool_description=description)
        tools = [tool1, tool2, tool3]
        
        # Email manager for handoffs
        handoffs = []
        if use_handoffs:
            email_manager = EmailManagerAgent(model).agent
            handoffs = [email_manager]
        
        instructions = """
        You are a Sales Manager at ComplAI. Your goal is to find the single best cold sales email using the sales_agent tools.
        
        Follow these steps carefully:
        1. Generate Drafts: Use all three sales_agent tools to generate three different email drafts. Do not proceed until all three drafts are ready.
        
        2. Evaluate and Select: Review the drafts and choose the single best email using your judgment of which one is most effective.
        You can use the tools multiple times if you're not satisfied with the results from the first try.
        
        3. Handoff for Sending: Pass ONLY the winning email draft to the 'Email Manager' agent. The Email Manager will take care of formatting and sending.
        
        Crucial Rules:
        - You must use the sales agent tools to generate the drafts — do not write them yourself.
        - You must hand off exactly ONE email to the Email Manager — never more than one.
        """ if use_handoffs else """
        You are a Sales Manager at ComplAI. Your goal is to find the single best cold sales email using the sales_agent tools.
        
        Follow these steps carefully:
        1. Generate Drafts: Use all three sales_agent tools to generate three different email drafts. Do not proceed until all three drafts are ready.
        
        2. Evaluate and Select: Review the drafts and choose the single best email using your judgment of which one is most effective.
        
        3. Return the best email as your final output.
        
        Crucial Rules:
        - You must use the sales agent tools to generate the drafts — do not write them yourself.
        """
        
        self.agent = Agent(
            name="Sales Manager",
            instructions=instructions,
            tools=tools,
            handoffs=handoffs,
            model=model,
        )

