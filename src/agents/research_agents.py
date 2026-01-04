"""
Research agents for deep research functionality
"""

from pydantic import BaseModel, Field
from agents import Agent, WebSearchTool, ModelSettings


class WebSearchItem(BaseModel):
    """Represents a single web search item"""
    reason: str = Field(description="Your reasoning for why this search is important to the query.")
    query: str = Field(description="The search term to use for the web search.")


class WebSearchPlan(BaseModel):
    """Plan containing multiple web searches"""
    searches: list[WebSearchItem] = Field(description="A list of web searches to perform to best answer the query.")


class ReportData(BaseModel):
    """Structured output for research reports"""
    short_summary: str = Field(description="A short 2-3 sentence summary of the findings.")
    markdown_report: str = Field(description="The final report")
    follow_up_questions: list[str] = Field(description="Suggested topics to research further")


class PlannerAgent:
    """Agent that plans research queries"""
    
    def __init__(self, num_searches: int = 5, model: str = "gpt-4o-mini"):
        self.num_searches = num_searches
        self.agent = Agent(
            name="PlannerAgent",
            instructions=(
                f"You are a helpful research assistant. Given a query, come up with a set of web searches "
                f"to perform to best answer the query. Output {num_searches} terms to query for."
            ),
            model=model,
            output_type=WebSearchPlan,
        )


class SearchAgent:
    """Agent that performs web searches"""
    
    def __init__(self, model: str = "gpt-4o-mini"):
        self.agent = Agent(
            name="Search agent",
            instructions=(
                "You are a research assistant. Given a search term, you search the web for that term and "
                "produce a concise summary of the results. The summary must 2-3 paragraphs and less than 300 "
                "words. Capture the main points. Write succintly, no need to have complete sentences or good "
                "grammar. This will be consumed by someone synthesizing a report, so its vital you capture the "
                "essence and ignore any fluff. Do not include any additional commentary other than the summary itself."
            ),
            tools=[WebSearchTool(search_context_size="low")],
            model=model,
            model_settings=ModelSettings(tool_choice="required"),
        )


class WriterAgent:
    """Agent that writes research reports"""
    
    def __init__(self, model: str = "gpt-4o-mini"):
        self.agent = Agent(
            name="WriterAgent",
            instructions=(
                "You are a senior researcher tasked with writing a cohesive report for a research query. "
                "You will be provided with the original query, and some initial research done by a research assistant.\n"
                "You should first come up with an outline for the report that describes the structure and "
                "flow of the report. Then, generate the report and return that as your final output.\n"
                "The final output should be in markdown format, and it should be lengthy and detailed. Aim "
                "for 5-10 pages of content, at least 1000 words."
            ),
            model=model,
            output_type=ReportData,
        )


class EmailAgent:
    """Agent that sends formatted emails"""
    
    def __init__(self, model: str = "gpt-4o-mini"):
        from ..utils.email_tools import send_email
        
        self.agent = Agent(
            name="Email agent",
            instructions=(
                "You are able to send a nicely formatted HTML email based on a detailed report. "
                "You will be provided with a detailed report. You should use your tool to send one email, "
                "providing the report converted into clean, well presented HTML with an appropriate subject line."
            ),
            tools=[send_email],
            model=model,
        )

