import os
from dotenv import load_dotenv

# Optional import (to allow testing without the package installed)
try:
    import google.generativeai as genai
except ImportError:
    genai = None


class AIClient:
    """
    Abstract interface for any AI model client.
    Subclasses must implement analyze_text().
    """
    def analyze_text(self, text: str) -> str:
        raise NotImplementedError("Subclasses must implement this method.")


class GeminiClient(AIClient):
    """
    Implementation of AIClient using Google's Gemini API.
    Default model: models/gemini-2.5-flash (fast and free tier).
    """

    def __init__(self, model_name: str = "models/gemini-2.0-flash"):
        # Load API key from .env
        load_dotenv()
        self.api_key = os.getenv("GEMINI_API_KEY")

        if not self.api_key:
            raise ValueError("❌ GEMINI_API_KEY not found. Please add it to your .env file.")

        if not genai:
            raise ImportError("google-generativeai is not installed. Run `pip install google-generativeai`")

        # Optional: silence gRPC warnings
        os.environ["GRPC_VERBOSITY"] = "NONE"
        os.environ["GRPC_TRACE"] = ""

        # Configure Gemini
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel(model_name)

        print(f"🤖 GeminiClient initialized with model: {model_name}")

    def analyze_text(self, text: str) -> str:
        """
        Send text to Gemini and return the raw model response as plain text.
        """
        print("🧠 Sending text to Gemini...")
        response = self.model.generate_content(text)
        return response.text
