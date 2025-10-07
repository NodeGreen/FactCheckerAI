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
    # Create the 'downloads' folder in the project root if it doesn't exist
    downloads_dir = os.path.join(os.getcwd(), "downloads")
    os.makedirs(downloads_dir, exist_ok=True)

    # Generate a unique file name based on current timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = os.path.join(downloads_dir, f"audio_{timestamp}.mp3")

    # yt_dlp configuration
    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": output_file,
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

    print(f"✅ Audio saved to: {output_file}")
    return output_file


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

    print(f"📂 Using local file: {path_or_url}")
    return path_or_url
