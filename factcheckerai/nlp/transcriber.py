import io
import time
from faster_whisper import WhisperModel


def transcribe_audio(audio_data: io.BytesIO, model_size: str = "tiny", save_to_disk: bool = False):
    """
    Transcribe an in-memory audio (BytesIO) with Faster-Whisper.
    Returns transcript text as string.
    Optionally saves the transcript to disk.
    """
    model = WhisperModel(model_size, compute_type="int8")
    audio_data.seek(0)

    print(f"🧠 Transcribing in memory using {model_size} model...")
    start_time = time.time()
    segments, info = model.transcribe(audio_data)
    elapsed = time.time() - start_time

    text = " ".join(seg.text.strip() for seg in segments if seg.text.strip())

    if save_to_disk:
        import os
        from datetime import datetime
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        out_path = os.path.join("downloads", f"transcript_{ts}.txt")
        os.makedirs("downloads", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"✅ Transcript saved to: {out_path}")

    print(f"⏱️ Done in {elapsed:.2f}s (length {info.duration:.2f}s)")
    return text
