from factcheckerai.ai.client import GeminiClient
from factcheckerai.ai.factchecker import FactChecker
from factcheckerai.ai.schemas import FactCheckRequest

client = GeminiClient(model_name="models/gemini-2.5-flash")
checker = FactChecker(client)

request = FactCheckRequest(text="The moon is made of cheese.")
result = checker.analyze(request)

print(result)
