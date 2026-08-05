"""
agent/agronomy_agent.py

Agronomy Agent Engine running direct Google GenAI SDK execution
with automatic fallback across active 3.5 series Gemini endpoints.
"""

import os
import time
from typing import Dict, Any, Optional
from dotenv import load_dotenv
from google import genai
from agent.prompt import get_agent_prompt

load_dotenv()


class AgronomyAgentEngine:
    def __init__(self, api_key: Optional[str] = None):
        load_dotenv()
        self.api_key = api_key or os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
        
        if not self.api_key:
            print("\n[WARNING] GOOGLE_API_KEY is not set. AgriAgent will run in offline mode.")
            self.client = None
        else:
            self.client = genai.Client(api_key=self.api_key)

    def run_query(self, query: str, context: Optional[Dict[str, Any]] = None) -> str:
        if not self.client:
            return "AgriAgent is currently offline. Please set your GOOGLE_API_KEY in a .env file or environment variable."

        formatted_prompt = get_agent_prompt(user_query=query, context=context)
        
        # Primary active 3.5 models confirmed available on your API key list
        candidate_models = [
            "gemini-3.5-flash",
            "gemini-3.5-flash-lite"
        ]

        last_error = ""

        for model_name in candidate_models:
            try:
                response = self.client.models.generate_content(
                    model=model_name,
                    contents=formatted_prompt,
                )
                if response.text:
                    return response.text
            except Exception as e:
                err_str = str(e)
                last_error = err_str
                print(f"[DEBUG] Attempt with model '{model_name}' failed: {err_str}")
                time.sleep(1)
                continue

        if "429" in last_error or "RESOURCE_EXHAUSTED" in last_error:
            return "The AI assistant is temporarily rate-limited by Google API free quotas. Please wait a moment before sending another message."

        return f"Unable to process query. Details: {last_error}"