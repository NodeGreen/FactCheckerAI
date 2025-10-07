"""
Manual test for in-memory transcription.
"""
from factcheckerai.io.downloader import download_audio
from factcheckerai.nlp.transcriber import transcribe_audio

print("🎤 Downloading audio...")
audio_data = download_audio("https://www.youtube.com/shorts/7i8ueCZMeeQ")

print("🧠 Transcribing in memory...")
text = transcribe_audio(audio_data, model_size="tiny")

print("\n🗣️ Transcript preview:")
print(text[:400], "..." if len(text) > 400 else "")
