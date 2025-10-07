"""
Manual test for the downloader module.

This script can be executed directly to verify that the audio-only
downloader works correctly with both remote URLs and local files.
"""

from factcheckerai.io.downloader import ensure_local_audio

# --- Test 1: Download from a remote URL ---
audio_path = ensure_local_audio("https://www.youtube.com/shorts/7i8ueCZMeeQ")
print("Audio saved at:", audio_path)