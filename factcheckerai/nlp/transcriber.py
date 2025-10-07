import os
import time
from datetime import datetime
from faster_whisper import WhisperModel


def transcribe_audio(audio_path: str, model_size: str = "tiny") -> str:
    """
    Transcribe the given audio file (.mp3, .wav, etc.) using the Faster-Whisper model.
    The transcript is saved in the same folder as the audio file (usually 'downloads/').

    Args:
        audio_path (str): Path to the local audio file.
        model_size (str): Model size to use. Options: "tiny", "base", "small", "medium".

    Returns:
        str: Path to the saved transcript (.txt file).
    """
    # Validate input file
    if not os.path.exists(audio_path):
        raise FileNotFoundError(f"Audio file not found: {audio_path}")

    # Define where to save the transcript (same folder as audio)
    audio_dir = os.path.dirname(audio_path)
    audio_name = os.path.splitext(os.path.basename(audio_path))[0]
    output_file = os.path.join(audio_dir, f"{audio_name}.txt")

    # Load the Faster-Whisper model
    print(f"🧠 Loading Faster-Whisper model: {model_size} (optimized for Mac Mini)")
    model = WhisperModel(model_size, compute_type="int8")

    # Run transcription
    print(f"🎧 Transcribing: {audio_path}")
    start_time = time.time()
    segments, info = model.transcribe(audio_path)
    elapsed = time.time() - start_time

    # Collect text
    text_lines = [segment.text.strip() for segment in segments if segment.text.strip()]
    transcript_text = " ".join(text_lines)

    # Save output next to the audio file
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(transcript_text)

    print(f"✅ Transcript saved to: {output_file}")
    print(f"⏱️ Processing time: {elapsed:.2f}s | Audio length: {info.duration:.2f}s")

    return output_file
