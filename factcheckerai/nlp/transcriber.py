import os
import io
import time
from datetime import datetime
from faster_whisper import WhisperModel


def transcribe_audio(audio_data: io.BytesIO, model_size: str = "tiny", save_to_disk: bool = False) -> str:
    """
    Transcribe an in-memory audio (BytesIO) using Faster-Whisper.
    Returns transcript text as string.
    - If save_to_disk=True → saved to ./downloads/
    - Otherwise → temporary file is deleted automatically.
    """
    base_dir = os.getcwd()
    tmp_dir = os.path.join(base_dir, "tmp")
    os.makedirs(tmp_dir, exist_ok=True)

    # Write temporary file (required by Faster-Whisper)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    tmp_audio_path = os.path.join(tmp_dir, f"audio_{timestamp}.wav")

    with open(tmp_audio_path, "wb") as tmp_file:
        tmp_file.write(audio_data.getbuffer())

    model = WhisperModel(model_size, compute_type="int8")

    segments, _ = model.transcribe(tmp_audio_path)
    text = " ".join(seg.text.strip() for seg in segments if seg.text.strip())

    if save_to_disk:
        downloads_dir = os.path.join(base_dir, "downloads")
        os.makedirs(downloads_dir, exist_ok=True)
        transcript_path = os.path.join(downloads_dir, f"transcript_{timestamp}.txt")
        with open(transcript_path, "w", encoding="utf-8") as f:
            f.write(text)

    # Clean up temp file
    if os.path.exists(tmp_audio_path):
        os.remove(tmp_audio_path)

    return text
