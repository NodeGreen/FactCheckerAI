import os
from datetime import datetime
from urllib.parse import urlparse
from yt_dlp import YoutubeDL


def is_url(path: str) -> bool:
    """Return True if the given string is a valid HTTP or HTTPS URL."""
    result = urlparse(path)
    return result.scheme in ("http", "https")


def download_audio(url: str) -> str:
    """
    Download only the audio track from a given URL (YouTube, TikTok, Instagram, etc.)
    and save it inside the project 'downloads/' folder.

    Returns:
        str: Full path to the downloaded .mp3 file.
    """
    # Create 'downloads' folder if it doesn't exist
    downloads_dir = os.path.join(os.getcwd(), "downloads")
    os.makedirs(downloads_dir, exist_ok=True)

    # Generate a unique base file name (without extension)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_base = os.path.join(downloads_dir, f"audio_{timestamp}")

    # yt_dlp configuration
    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": output_base,   # no extension!
        "quiet": True,
        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "192",
        }],
    }

    print(f"🎧 Downloading audio from: {url}")
    with YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

    # yt_dlp automatically adds .mp3 extension
    final_path = output_base + ".mp3"

    # --- Verify that file exists and is not empty ---
    if not os.path.exists(final_path):
        raise FileNotFoundError(f"Download failed: {final_path} not found.")
    if os.path.getsize(final_path) == 0:
        raise RuntimeError(f"Downloaded file is empty: {final_path}")

    print(f"✅ Audio saved to: {final_path}")
    return final_path


def ensure_local_audio(path_or_url: str) -> str:
    """
    Accepts either:
      - a remote URL (YouTube, TikTok, Instagram, etc.) → downloads the audio
      - a local file path (mp3/mp4) → validates its existence

    Returns:
        str: Local path to an audio file ready for transcription.
    """
    if is_url(path_or_url):
        return download_audio(path_or_url)

    if not os.path.exists(path_or_url):
        raise FileNotFoundError(f"❌ File not found: {path_or_url}")

    if os.path.getsize(path_or_url) == 0:
        raise RuntimeError(f"❌ File is empty: {path_or_url}")

    print(f"📂 Using local file: {path_or_url}")
    return path_or_url
