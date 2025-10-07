from factcheckerai.io.downloader import ensure_local_audio
from factcheckerai.nlp.transcriber import transcribe_audio

# Step 1: Download or use existing audio
audio_path = ensure_local_audio("https://www.youtube.com/watch?v=dQw4w9WgXcQ")

# Step 2: Transcribe
transcript_path = transcribe_audio(audio_path, model_size="tiny")

print("Transcript file:", transcript_path)
