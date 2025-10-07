import argparse
from factcheckerai.io.downloader import ensure_local_audio
from factcheckerai.nlp.transcriber import transcribe_audio
from factcheckerai.ai.client import GeminiClient
from factcheckerai.ai.factchecker import FactChecker
from factcheckerai.ai.schemas import FactCheckRequest


def run_pipeline(input_source: str, skip_ai: bool = False):
    """
    Complete pipeline:
    1️⃣ Download audio (or use local file)
    2️⃣ Transcribe to text
    3️⃣ Run factual accuracy analysis (optional)
    """

    # --- 1️⃣ Audio extraction ---
    audio_path = ensure_local_audio(input_source)

    # --- 2️⃣ Transcription ---
    transcript_path = transcribe_audio(audio_path)
    with open(transcript_path, "r", encoding="utf-8") as f:
        text = f.read()

    print("\n🗣️ TRANSCRIPT PREVIEW:")
    print(text[:600], "..." if len(text) > 600 else "")
    print()

    # --- 3️⃣ AI analysis (optional) ---
    if skip_ai:
        print("⚙️ Skipping AI analysis (--skip-ai flag).")
        return

    print("🤖 Running factual accuracy analysis with Gemini...\n")
    client = GeminiClient(model_name="models/gemini-2.0-flash")
    checker = FactChecker(client)

    request = FactCheckRequest(text=text)
    result = checker.analyze(request)

    # --- 4️⃣ Output results ---
    print("📊 FACT-CHECK RESULT")
    print(f"Accuracy: {result.accuracy:.2f}")
    print(f"Comment:  {result.comment}")


def main():
    parser = argparse.ArgumentParser(description="FactCheckerAI CLI")
    parser.add_argument(
        "-i", "--input",
        required=True,
        help="URL or local path to a video/audio file"
    )
    parser.add_argument(
        "--skip-ai",
        action="store_true",
        help="Run only download + transcription, skip AI analysis"
    )

    args = parser.parse_args()
    run_pipeline(args.input, skip_ai=args.skip_ai)


if __name__ == "__main__":
    main()
