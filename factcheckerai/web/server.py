from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from factcheckerai.io.downloader import download_audio
from factcheckerai.nlp.transcriber import transcribe_audio
from factcheckerai.ai.client import GeminiClient
from factcheckerai.ai.factchecker import FactChecker, FactCheckRequest
import traceback

app = FastAPI(title="FactCheckerAI Web")

# Static + templates
app.mount("/static", StaticFiles(directory="factcheckerai/web/static"), name="static")
templates = Jinja2Templates(directory="factcheckerai/web/templates")


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    """Serve the main HTML page."""
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/analyze", response_class=JSONResponse)
async def analyze(url: str = Form(...)):
    """
    Main endpoint for the fact-checking process.
    Orchestrates download → transcription → AI analysis.
    """
    try:
        # Step 1. Download
        audio_bytes = download_audio(url)

        # Step 2. Transcribe
        transcript = transcribe_audio(audio_bytes)

        # Step 3. Analyze with Gemini
        client = GeminiClient()
        checker = FactChecker(client)
        result = checker.analyze(FactCheckRequest(text=transcript))

        return {
            "accuracy": result.accuracy,
            "comment": result.comment
        }

    except Exception as e:
        traceback.print_exc()
        return JSONResponse(
            status_code=500,
            content={"error": f"Internal error: {str(e)}"}
        )
