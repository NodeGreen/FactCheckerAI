"""
Manual test for Gemini-based fact checking.
"""
from factcheckerai.ai.client import GeminiClient
from factcheckerai.ai.factchecker import FactChecker
from factcheckerai.ai.schemas import FactCheckRequest

client = GeminiClient(model_name="models/gemini-2.0-flash")
checker = FactChecker(client)

request = FactCheckRequest(text="The Earth is flat and the Moon is made of cheese.")
result = checker.analyze(request)

print("📊 FACT-CHECK RESULT")
print(f"Accuracy: {result.accuracy:.2f}")
print(f"Comment:  {result.comment}")
