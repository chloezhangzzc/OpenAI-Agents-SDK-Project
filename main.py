"""
Main entry point for OpenAI Agents Project
"""

import asyncio
import argparse
from dotenv import load_dotenv
from src.services.research_service import ResearchService
from src.services.sales_service import SalesService


def main():
    """Main CLI interface"""
    load_dotenv(override=True)
    
    parser = argparse.ArgumentParser(description="OpenAI Agents Project - Multi-Agent System")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # Research command
    research_parser = subparsers.add_parser("research", help="Run deep research")
    research_parser.add_argument("query", help="Research query")
    research_parser.add_argument("--no-email", action="store_true", help="Don't send email")
    
    # Sales command
    sales_parser = subparsers.add_parser("sales", help="Generate sales email")
    sales_parser.add_argument("message", help="Email message/prompt")
    sales_parser.add_argument("--mode", choices=["single", "multiple", "select"], 
                            default="single", help="Generation mode")
    
    args = parser.parse_args()
    
    if args.command == "research":
        asyncio.run(run_research(args.query, not args.no_email))
    elif args.command == "sales":
        asyncio.run(run_sales(args.message, args.mode))
    else:
        parser.print_help()


async def run_research(query: str, send_email: bool = True):
    """Run research workflow"""
    print(f"Starting research for: {query}\n")
    service = ResearchService()
    
    async for update in service.run(query, send_email=send_email):
        print(update)
        if update.startswith("#"):
            print("\n" + "="*80 + "\n")


async def run_sales(message: str, mode: str = "single"):
    """Run sales email workflow"""
    print(f"Generating sales email: {message}\n")
    service = SalesService()
    
    if mode == "single":
        result = await service.generate_and_send_email(message)
        print("\nGenerated Email:")
        print("="*80)
        print(result)
    elif mode == "multiple":
        results = await service.generate_multiple_emails(message)
        for i, email in enumerate(results, 1):
            print(f"\nEmail {i}:")
            print("="*80)
            print(email)
    elif mode == "select":
        result = await service.select_best_email(message)
        print("\nSelected Best Email:")
        print("="*80)
        print(result)


if __name__ == "__main__":
    main()

