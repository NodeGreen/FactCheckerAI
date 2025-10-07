import os
import sys
import logging
from dotenv import load_dotenv

# ─── Ambiente C-level prima di importare genai ───
os.environ["GLOG_minloglevel"] = "2"
os.environ["GRPC_VERBOSITY"] = "ERROR"
os.environ["GRPC_CPP_ENABLE_LOGGING"] = "0"
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"

logging.getLogger("absl").setLevel(logging.ERROR)
logging.getLogger("grpc").setLevel(logging.ERROR)
logging.getLogger("tensorflow").setLevel(logging.ERROR)

# Optional import
try:
    import google.generativeai as genai
except ImportError:
    genai = None

# Suppress stderr context as prima
import contextlib
@contextlib.contextmanager
def suppress_stderr():
    with open(os.devnull, "w") as devnull:
        old_stderr = sys.stderr
        sys.stderr = devnull
        try:
            yield
        finally:
            sys.stderr = old_stderr


class AIClient:
    def analyze_text(self, text: str) -> str:
        raise NotImplementedError()


class GeminiClient(AIClient):
    def __init__(self, model_name: str = "models/gemini-2.0-flash"):
        load_dotenv()
        self.api_key = os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("❌ GEMINI_API_KEY not found")

        if not genai:
            raise ImportError("google-generativeai not installed")

        # usa REST se possibile
        try:
            genai.configure(api_key=self.api_key, transport="rest")
        except TypeError:
            # fallback se `transport` non è supportato
            genai.configure(api_key=self.api_key)

        self.model = genai.GenerativeModel(model_name)
        print(f"🤖 GeminiClient initialized with model: {model_name}")

    def analyze_text(self, text: str) -> str:
        print("🧠 Sending text to Gemini...")
        with suppress_stderr():
            response = self.model.generate_content(text)
        return response.text
