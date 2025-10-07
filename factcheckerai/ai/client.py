import os
from dotenv import load_dotenv

# Optional: we import the Gemini library, but won't call it until you have the key
try:
    import google.generativeai as genai
except ImportError:
    genai = None


class AIClient:
    """
    Abstract interface for an AI model client.
    Different providers (Gemini, OpenAI, Anthropic, etc.) can extend this.
    """
    def analyze_text(self, text: str) -> str:
        raise NotImplementedError("Subclasses must implement this method.")


class GeminiClient(AIClient):
    """
    Concrete implementation of AIClient using Google's Gemini API.
    """
    def __init__(self, model_name: str = "gemini-1.5-flash"):
        # Load API key from .env file
        load_dotenv()
        self.api_key = os.getenv("GEMINI_API_KEY")

        if not self.api_key:
            raise ValueError("❌ GEMINI_API_KEY not found. Please add it to your .env file.")

        if not genai:
            raise ImportError("google-generativeai is not installed. Please run `pip install google-generativeai`")

        # Configure Gemini client
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel(model_name)
        print(f"🤖 GeminiClient initialized with model: {model_name}")

    def analyze_text(self, text: str) -> str:
        """
        Send text to Gemini and return the model's response as a string.
        """
        print("🧠 Sending text to Gemini...")
        response = self.model.generate_content(text)
        return response.text
