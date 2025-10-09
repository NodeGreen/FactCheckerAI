import argparse
import time
from rich.console import Console
from rich.status import Status

from factcheckerai.io.downloader import download_audio
from factcheckerai.nlp.transcriber import transcribe_audio
from factcheckerai.ai.client import GeminiClient
from factcheckerai.ai.factchecker import FactChecker
from factcheckerai.ai.schemas import FactCheckRequest

console = Console()


def step(title: str, func, *args, **kwargs):
    """Run a pipeline step with a single, clean spinner."""
    with Status(f"{title}", spinner="dots", spinner_style="cyan", console=console):
        result = func(*args, **kwargs)
        time.sleep(0.3)
    console.print(f"[green]✓[/green] {title}")
    return result


def run_pipeline(input_source: str, skip_ai: bool = False, save_to_disk: bool = False):
    console.rule("[bold white]FactCheckerAI Pipeline")

    start_time = time.time()

    # 1️⃣ Download audio
    audio_data = step("[1/3] Downloading audio...", download_audio, input_source, save_to_disk=save_to_disk)

    # 2️⃣ Transcription
    text = step("[2/3] Transcribing audio...", transcribe_audio, audio_data, "tiny", save_to_disk)

    # Transcript preview
    console.print("\n[bold yellow]Transcript preview:[/bold yellow]")
    preview = text[:600] + ("..." if len(text) > 600 else "")
    console.print(preview + "\n")

    # 3️⃣ AI Analysis
    if skip_ai:
        console.print("[grey62]Skipping AI analysis (--skip-ai).[/grey62]")
        return

    def analyze():
        client = GeminiClient(model_name="models/gemini-2.5-flash")
        checker = FactChecker(client)
        request = FactCheckRequest(text=text)
        return checker.analyze(request)

    result = step("[3/3] Analyzing with Gemini...", analyze)

    # Results
    total_time = time.time() - start_time
    console.rule("[bold white]Results")
    console.print(f"Accuracy: [cyan]{result.accuracy:.2f}[/cyan]")
    console.print(f"Comment:  [white]{result.comment}[/white]")
    console.print(f"[dim]Total time: {total_time:.1f}s[/dim]")
    console.rule(style="dim")


def main():
    parser = argparse.ArgumentParser(description="FactCheckerAI CLI (simple)")
    parser.add_argument("-i", "--input", required=True, help="Video URL or local file path")
    parser.add_argument("--skip-ai", action="store_true", help="Skip AI analysis step")
    parser.add_argument("--save", action="store_true", help="Save temporary files (debug)")
    args = parser.parse_args()

    run_pipeline(args.input, skip_ai=args.skip_ai, save_to_disk=args.save)


if __name__ == "__main__":
    main()
