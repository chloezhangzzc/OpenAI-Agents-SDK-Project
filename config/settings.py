"""
Application configuration settings
"""

import os
from dotenv import load_dotenv

load_dotenv(override=True)


class Settings:
    """Application settings"""
    
    # OpenAI
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    
    # SendGrid
    SENDGRID_API_KEY = os.getenv("SENDGRID_API_KEY")
    SENDGRID_FROM_EMAIL = os.getenv("SENDGRID_FROM_EMAIL", "your_email@example.com")
    SENDGRID_TO_EMAIL = os.getenv("SENDGRID_TO_EMAIL", "recipient@example.com")
    
    # Optional: Multi-model support
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
    DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    
    # Default model
    DEFAULT_MODEL = os.getenv("DEFAULT_MODEL", "gpt-4o-mini")
    
    # Research settings
    DEFAULT_NUM_SEARCHES = int(os.getenv("DEFAULT_NUM_SEARCHES", "5"))
    
    @classmethod
    def validate(cls):
        """Validate required settings"""
        if not cls.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY is required")
        return True

