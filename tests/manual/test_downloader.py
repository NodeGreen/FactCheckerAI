"""
Manual test for in-memory downloader.
"""
from factcheckerai.io.downloader import download_audio

print("🎧 Testing in-memory audio download...")
audio_data = download_audio("https://www.youtube.com/watch?v=dQw4w9WgXcQ")

# Verify type and size
print(f"✅ Type: {type(audio_data)} | Size: {len(audio_data.getbuffer()) / 1024:.1f} KB")
print("✅ Downloader works in memory.")
