"""
Model configuration utilities for multi-provider support
"""

import os
from openai import AsyncOpenAI
from agents import OpenAIChatCompletionsModel

# Base URLs for different providers
GEMINI_BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"
DEEPSEEK_BASE_URL = "https://api.deepseek.com/v1"
GROQ_BASE_URL = "https://api.groq.com/openai/v1"


def setup_custom_models():
    """Set up custom model clients for different providers"""
    models = {}
    
    deepseek_api_key = os.getenv('DEEPSEEK_API_KEY')
    google_api_key = os.getenv('GOOGLE_API_KEY')
    groq_api_key = os.getenv('GROQ_API_KEY')
    
    if deepseek_api_key:
        deepseek_client = AsyncOpenAI(base_url=DEEPSEEK_BASE_URL, api_key=deepseek_api_key)
        models['deepseek'] = OpenAIChatCompletionsModel(
            model="deepseek-chat",
            openai_client=deepseek_client
        )
        print("✓ DeepSeek model configured")
    
    if google_api_key:
        gemini_client = AsyncOpenAI(base_url=GEMINI_BASE_URL, api_key=google_api_key)
        models['gemini'] = OpenAIChatCompletionsModel(
            model="gemini-2.0-flash",
            openai_client=gemini_client
        )
        print("✓ Gemini model configured")
    
    if groq_api_key:
        groq_client = AsyncOpenAI(base_url=GROQ_BASE_URL, api_key=groq_api_key)
        models['llama'] = OpenAIChatCompletionsModel(
            model="llama-3.3-70b-versatile",
            openai_client=groq_client
        )
        print("✓ Llama 3.3 model configured")
    
    return models

