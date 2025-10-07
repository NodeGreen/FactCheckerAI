import argparse
from factcheckerai.io.downloader import download_audio
from factcheckerai.nlp.transcriber import transcribe_audio
from factcheckerai.ai.client import GeminiClient
from factcheckerai.ai.factchecker import FactChecker
from factcheckerai.ai.schemas import FactCheckRequest


def run_pipeline(input_source: str, skip_ai: bool = False, save_to_disk: bool = False):
    """Full pipeline entirely in memory, with optional disk saving."""
    # 1️⃣ Download
    audio_data = download_audio(input_source, save_to_disk=save_to_disk)

    # 2️⃣ Transcribe
    text = transcribe_audio(audio_data, save_to_disk=save_to_disk)

    print("\n🗣️ TRANSCRIPT PREVIEW:")
    print(text[:600], "..." if len(text) > 600 else "")

    if skip_ai:
        print("⚙️ Skipping AI analysis (--skip-ai flag).")
        return

    # 3️⃣ AI Analysis
    print("\n🤖 Running factual accuracy analysis...\n")
    client = GeminiClient(model_name="models/gemini-2.0-flash")
    checker = FactChecker(client)

    request = FactCheckRequest(text=text)
    result = checker.analyze(request)

    print("📊 FACT-CHECK RESULT")
    print(f"Accuracy: {result.accuracy:.2f}")
    print(f"Comment:  {result.comment}")


def main():
    parser = argparse.ArgumentParser(description="FactCheckerAI CLI (in-memory optimized)")
    parser.add_argument("-i", "--input", required=True, help="Video URL or path to local file")
    parser.add_argument("--skip-ai", action="store_true", help="Skip AI analysis")
    parser.add_argument("--save", action="store_true", help="Save files to disk (debug mode)")

    args = parser.parse_args()
    run_pipeline(args.input, skip_ai=args.skip_ai, save_to_disk=args.save)


if __name__ == "__main__":
    main()
