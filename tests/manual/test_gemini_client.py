"""
Manual test for the GeminiClient configuration.
Does not call the real API unless a valid key is set in .env.
"""

from factcheckerai.ai.client import GeminiClient

try:
    client = GeminiClient()
    print("✅ Gemini client initialized correctly!")
except Exception as e:
    print("⚠️ Initialization failed:", e)