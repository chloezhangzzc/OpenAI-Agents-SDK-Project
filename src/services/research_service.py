"""
Research service for deep research functionality
"""

import asyncio
from agents import Runner, trace, gen_trace_id
from ..agents.research_agents import (
    PlannerAgent, SearchAgent, WriterAgent, EmailAgent,
    WebSearchPlan, WebSearchItem, ReportData
)
from typing import AsyncGenerator


class ResearchService:
    """Service for managing deep research workflows"""
    
    def __init__(self, num_searches: int = 5, model: str = "gpt-4o-mini"):
        self.planner = PlannerAgent(num_searches, model)
        self.searcher = SearchAgent(model)
        self.writer = WriterAgent(model)
        self.emailer = EmailAgent(model)
    
    async def run(self, query: str, send_email: bool = True) -> AsyncGenerator[str, None]:
        """Run the deep research process, yielding status updates and the final report"""
        trace_id = gen_trace_id()
        with trace("Research trace", trace_id=trace_id):
            yield f"View trace: https://platform.openai.com/traces/trace?trace_id={trace_id}"
            yield "Starting research..."
            
            search_plan = await self.plan_searches(query)
            yield f"Searches planned ({len(search_plan.searches)} searches), starting to search..."
            
            search_results = await self.perform_searches(search_plan)
            yield "Searches complete, writing report..."
            
            report = await self.write_report(query, search_results)
            yield "Report written"
            
            if send_email:
                yield "Sending email..."
                await self.send_email(report)
                yield "Email sent, research complete"
            else:
                yield "Research complete"
            
            yield report.markdown_report
    
    async def plan_searches(self, query: str) -> WebSearchPlan:
        """Plan the searches to perform for the query"""
        result = await Runner.run(
            self.planner.agent,
            f"Query: {query}",
        )
        return result.final_output_as(WebSearchPlan)
    
    async def perform_searches(self, search_plan: WebSearchPlan) -> list[str]:
        """Perform the searches for the query"""
        tasks = [asyncio.create_task(self.search(item)) for item in search_plan.searches]
        results = []
        for task in asyncio.as_completed(tasks):
            result = await task
            if result is not None:
                results.append(result)
        return results
    
    async def search(self, item: WebSearchItem) -> str | None:
        """Perform a search for a single item"""
        input_text = f"Search term: {item.query}\nReason for searching: {item.reason}"
        try:
            result = await Runner.run(self.searcher.agent, input_text)
            return str(result.final_output)
        except Exception as e:
            print(f"Search failed for {item.query}: {e}")
            return None
    
    async def write_report(self, query: str, search_results: list[str]) -> ReportData:
        """Write the report for the query"""
        input_text = f"Original query: {query}\nSummarized search results: {search_results}"
        result = await Runner.run(self.writer.agent, input_text)
        return result.final_output_as(ReportData)
    
    async def send_email(self, report: ReportData) -> None:
        """Send the report via email"""
        await Runner.run(self.emailer.agent, report.markdown_report)

