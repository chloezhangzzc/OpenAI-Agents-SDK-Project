"""
Web application entry point with Gradio UI
"""

import gradio as gr
from dotenv import load_dotenv
from src.services.research_service import ResearchService
from src.services.sales_service import SalesService

load_dotenv(override=True)


async def run_research(query: str, send_email: bool):
    """Run research and yield updates"""
    if not query.strip():
        yield "Please enter a research query."
        return
    
    service = ResearchService()
    full_report = ""
    async for chunk in service.run(query, send_email=send_email):
        if chunk.startswith("#") or chunk.startswith("View trace"):
            full_report += chunk + "\n\n"
        else:
            full_report += chunk + "\n\n"
        yield full_report


async def generate_sales_email(message: str, mode: str):
    """Generate sales email"""
    service = SalesService()
    
    if mode == "Single (with handoff)":
        result = await service.generate_and_send_email(message)
        return result
    elif mode == "Multiple variations":
        results = await service.generate_multiple_emails(message)
        return "\n\n---\n\n".join([f"Email {i+1}:\n\n{email}" for i, email in enumerate(results)])
    else:  # Select best
        result = await service.select_best_email(message)
        return result


def create_ui():
    """Create Gradio interface"""
    with gr.Blocks(theme=gr.themes.Default(primary_hue="sky"), title="OpenAI Agents Project") as ui:
        gr.Markdown("# 🤖 OpenAI Agents Project")
        gr.Markdown("A comprehensive multi-agent system for research and sales automation")
        
        with gr.Tabs():
            # Research Tab
            with gr.Tab("🔍 Deep Research"):
                gr.Markdown("### Research any topic with AI-powered agents")
                research_query = gr.Textbox(
                    label="Research Query",
                    placeholder="e.g., Latest AI Agent frameworks in 2025",
                    lines=2
                )
                research_send_email = gr.Checkbox(
                    label="Send email with report",
                    value=True
                )
                research_button = gr.Button("Start Research", variant="primary")
                research_output = gr.Markdown(label="Research Report")
                
                research_button.click(
                    fn=run_research,
                    inputs=[research_query, research_send_email],
                    outputs=research_output
                )
                research_query.submit(
                    fn=run_research,
                    inputs=[research_query, research_send_email],
                    outputs=research_output
                )
            
            # Sales Tab
            with gr.Tab("📧 Sales Email Automation"):
                gr.Markdown("### Generate and send professional sales emails")
                sales_message = gr.Textbox(
                    label="Email Prompt",
                    placeholder="e.g., Send a cold sales email addressed to Dear CEO",
                    lines=3
                )
                sales_mode = gr.Radio(
                    choices=["Single (with handoff)", "Multiple variations", "Select best"],
                    value="Single (with handoff)",
                    label="Generation Mode"
                )
                sales_button = gr.Button("Generate Email", variant="primary")
                sales_output = gr.Textbox(
                    label="Generated Email",
                    lines=15
                )
                
                sales_button.click(
                    fn=generate_sales_email,
                    inputs=[sales_message, sales_mode],
                    outputs=sales_output
                )
                sales_message.submit(
                    fn=generate_sales_email,
                    inputs=[sales_message, sales_mode],
                    outputs=sales_output
                )
        
        gr.Markdown("---")
        gr.Markdown("### Features")
        gr.Markdown("""
        - **Deep Research**: Multi-agent system that plans, searches, and synthesizes comprehensive reports
        - **Sales Automation**: Generate professional sales emails with multiple agent styles
        - **Email Integration**: Automatic email formatting and delivery via SendGrid
        - **Multi-Model Support**: Works with OpenAI, Gemini, DeepSeek, and Groq models
        """)
    
    return ui


if __name__ == "__main__":
    ui = create_ui()
    ui.launch(inbrowser=True, server_name="0.0.0.0", server_port=7860)

