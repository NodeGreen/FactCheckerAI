import os
import io
import time
from datetime import datetime
from faster_whisper import WhisperModel


def transcribe_audio(audio_data: io.BytesIO, model_size: str = "tiny", save_to_disk: bool = False):
    """
    Transcribe an in-memory audio (BytesIO) using Faster-Whisper.
    Returns transcript text as string.
    - If save_to_disk=True → saved to ./downloads/
    - Otherwise → uses ./tmp/ for temporary files.
    """
    base_dir = os.getcwd()
    tmp_dir = os.path.join(base_dir, "tmp")
    os.makedirs(tmp_dir, exist_ok=True)

    # Save temporary audio file (Faster-Whisper requires a path, not BytesIO)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    tmp_audio_path = os.path.join(tmp_dir, f"audio_{timestamp}.wav")

    # Write audio bytes to temporary file
    with open(tmp_audio_path, "wb") as tmp_file:
        tmp_file.write(audio_data.getbuffer())

    # Load model and transcribe
    print(f"🧠 Transcribing using {model_size} model...")
    model = WhisperModel(model_size, compute_type="int8")

    start_time = time.time()
    segments, info = model.transcribe(tmp_audio_path)
    elapsed = time.time() - start_time

    text = " ".join(seg.text.strip() for seg in segments if seg.text.strip())

    # Save transcript if requested
    if save_to_disk:
        downloads_dir = os.path.join(base_dir, "downloads")
        os.makedirs(downloads_dir, exist_ok=True)
        transcript_path = os.path.join(downloads_dir, f"transcript_{timestamp}.txt")
        with open(transcript_path, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"✅ Transcript saved to: {transcript_path}")
    else:
        print("✅ Transcript kept in memory (not saved).")

    # Clean up temporary audio file
    if os.path.exists(tmp_audio_path):
        os.remove(tmp_audio_path)

    print(f"⏱️ Done in {elapsed:.2f}s | Audio length: {info.duration:.2f}s")
    return text
