import json
import os
import re
from factcheckerai.ai.schemas import FactCheckRequest, FactCheckResult
from factcheckerai.ai.client import AIClient


class FactChecker:
    """
    High-level logic for factual accuracy analysis.
    It receives an AIClient (Gemini, ChatGPT, etc.) at construction.
    """

    def __init__(self, client: AIClient):
        # Store the provided AI client instance
        self.client = client

        # Load external prompt from prompts/factcheck_master.txt
        project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        prompt_path = os.path.join(project_root, "prompts", "factcheck_master.txt")

        if not os.path.exists(prompt_path):
            raise FileNotFoundError(f"Prompt file not found at {prompt_path}")

        with open(prompt_path, "r", encoding="utf-8") as f:
            self.prompt_template = f.read()

    def analyze(self, request: FactCheckRequest) -> FactCheckResult:
        """
        Analyze text using the provided AI client and return an accuracy score.
        """
        prompt = f"{self.prompt_template}\n\nTranscript:\n{request.text}"
        response_text = self.client.analyze_text(prompt)

        # --- Clean response before parsing JSON ---
        response_text = response_text.strip()
        # Remove markdown fences like ```json ... ```
        response_text = re.sub(r"^```(?:json)?|```$", "", response_text, flags=re.MULTILINE).strip()

        try:
            data = json.loads(response_text)
            accuracy = float(data.get("accuracy", 0))
            comment = data.get("comment", "").strip()
        except Exception as e:
            print("⚠️ Invalid JSON returned:", e)
            print("Raw output:", response_text)
            accuracy = 0.0
            comment = "Model output could not be parsed."

        return FactCheckResult(accuracy=accuracy, comment=comment)
