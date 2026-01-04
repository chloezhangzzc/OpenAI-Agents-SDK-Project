# OpenAI Agents Project

A comprehensive multi-agent system built with OpenAI Agents SDK, featuring deep research capabilities and sales email automation.

## 🚀 Features

### Deep Research System
- **Intelligent Planning**: Automatically determines optimal search queries
- **Parallel Web Search**: Concurrent searches for efficient research
- **Comprehensive Reports**: Generates detailed, well-structured research reports
- **Email Delivery**: Automatically sends formatted reports via SendGrid

### Sales Email Automation
- **Multiple Agent Styles**: Professional, engaging, and concise email variations
- **Agent Collaboration**: Manager agent coordinates multiple specialized agents
- **Email Formatting**: Automatic HTML formatting and subject line generation
- **Best Selection**: AI-powered selection of the most effective email

### Advanced Capabilities
- **Multi-Model Support**: Works with OpenAI, Gemini, DeepSeek, and Groq
- **Structured Outputs**: Type-safe responses using Pydantic models
- **Web UI**: User-friendly Gradio interface
- **CLI Interface**: Command-line tools for automation

## 📋 Prerequisites

- Python 3.10 or higher
- OpenAI API key (required)
- SendGrid API key (optional, for email functionality)

## 🛠️ Installation

1. **Clone the repository:**
```bash
git clone <repository-url>
cd openai_agents_project
```

2. **Create a virtual environment:**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Configure environment variables:**
Create a `.env` file in the project root:
```env
# Required
OPENAI_API_KEY=your_openai_api_key_here

# Optional - for email functionality
SENDGRID_API_KEY=your_sendgrid_api_key_here
SENDGRID_FROM_EMAIL=your_verified_email@example.com
SENDGRID_TO_EMAIL=recipient@example.com

# Optional - for multi-model support
GOOGLE_API_KEY=your_google_api_key_here
DEEPSEEK_API_KEY=your_deepseek_api_key_here
GROQ_API_KEY=your_groq_api_key_here
```

## 🎯 Usage

### Web Interface (Recommended)

Launch the Gradio web interface:

```bash
python app.py
```

Then open your browser to `http://localhost:7860`

### Command Line Interface

#### Deep Research
```bash
python main.py research "Latest AI Agent frameworks in 2025"
```

With email disabled:
```bash
python main.py research "Latest AI Agent frameworks in 2025" --no-email
```

#### Sales Email Generation
```bash
# Single email with handoff
python main.py sales "Send a cold sales email addressed to Dear CEO"

# Multiple variations
python main.py sales "Write a cold sales email" --mode multiple

# Select best email
python main.py sales "Write a cold sales email" --mode select
```

### Python API

```python
import asyncio
from src.services.research_service import ResearchService
from src.services.sales_service import SalesService

# Research
async def research_example():
    service = ResearchService()
    async for update in service.run("Your research query"):
        print(update)

# Sales
async def sales_example():
    service = SalesService()
    email = await service.generate_and_send_email("Your message")
    print(email)

asyncio.run(research_example())
```

## 📁 Project Structure

```
openai_agents_project/
├── src/
│   ├── agents/              # Agent definitions
│   │   ├── base_agents.py
│   │   ├── research_agents.py
│   │   └── sales_agents.py
│   ├── services/           # Business logic
│   │   ├── research_service.py
│   │   └── sales_service.py
│   └── utils/              # Utilities
│       ├── email_tools.py
│       └── model_config.py
├── config/                 # Configuration
│   └── settings.py
├── main.py                 # CLI entry point
├── app.py                  # Web UI entry point
├── requirements.txt
└── README.md
```

## 🔧 Configuration

### Research Settings

Modify the number of searches in `src/services/research_service.py`:
```python
service = ResearchService(num_searches=3)  # Default is 5
```

### Model Selection

Use different models by passing the model parameter:
```python
from src.services.research_service import ResearchService

# Use a different model
service = ResearchService(model="gpt-4o")
```

### Multi-Model Support

To use alternative providers (Gemini, DeepSeek, Groq), add their API keys to your `.env` file and use custom models:

```python
from src.utils.model_config import setup_custom_models
from src.services.research_service import ResearchService

models = setup_custom_models()
if 'gemini' in models:
    service = ResearchService(model=models['gemini'])
```

## 💡 Use Cases

### Research System
- Market research
- Competitive analysis
- Content research
- Academic research assistance
- News aggregation

### Sales Automation
- Cold email generation
- Email campaign creation
- A/B testing email variations
- Automated follow-ups

## ⚠️ Cost Considerations

**Important**: The `WebSearchTool` from OpenAI costs approximately $0.025 per search. A typical research query with 5 searches costs about $0.125.

To reduce costs:
- Reduce the number of searches (modify `num_searches` parameter)
- Use alternative free search tools
- Test with shorter queries first

## 🐛 Troubleshooting

### SSL Certificate Errors

If you encounter SSL certificate errors:

```bash
pip install --upgrade certifi
```

Then in your code:
```python
import certifi
import os
os.environ['SSL_CERT_FILE'] = certifi.where()
```

### Email Not Sending

- Verify SendGrid API key
- Check sender email is verified in SendGrid
- Review SendGrid dashboard for delivery status
- Check spam folder

### Import Errors

Make sure you're running from the project root:
```bash
cd openai_agents_project
python app.py
```

## 📚 Documentation

- [OpenAI Agents SDK Documentation](https://openai.github.io/openai-agents-python/)
- [OpenAI Platform Traces](https://platform.openai.com/traces)

## 🤝 Contributing

This is a portfolio project. Feel free to fork and modify for your own use.

## 📄 License

This project is for educational and portfolio purposes.

## 🙏 Acknowledgments

Built with OpenAI Agents SDK and inspired by various agentic patterns and workflows.

