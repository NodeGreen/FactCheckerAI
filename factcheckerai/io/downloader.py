import os
import io
from datetime import datetime
from urllib.parse import urlparse
from yt_dlp import YoutubeDL


def is_url(path: str) -> bool:
    """Return True if the given string is a valid HTTP or HTTPS URL."""
    result = urlparse(path)
    return result.scheme in ("http", "https")


def download_audio(url: str, save_to_disk: bool = False) -> io.BytesIO:
    """
    Download audio from a URL and return it as BytesIO.
    - If save_to_disk=True → saved to ./downloads/
    - Otherwise → uses ./tmp/ and deletes temporary file after reading.
    """
    base_dir = os.getcwd()
    tmp_dir = os.path.join(base_dir, "tmp")
    os.makedirs(tmp_dir, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_base = os.path.join(tmp_dir, f"audio_{timestamp}")

    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": output_base,  # yt-dlp will append extension
        "quiet": True,
        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "192",
        }],
    }

    with YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

    # yt-dlp may produce .mp3, .m4a, or .opus
    final_path = next(
        (os.path.join(tmp_dir, f) for f in os.listdir(tmp_dir) if f.startswith(f"audio_{timestamp}")),
        None
    )

    if not final_path or not os.path.exists(final_path):
        raise RuntimeError(f"Download failed: no output found for {url}")

    with open(final_path, "rb") as f:
        audio_bytes = f.read()

    if save_to_disk:
        downloads_dir = os.path.join(base_dir, "downloads")
        os.makedirs(downloads_dir, exist_ok=True)
        final_save = os.path.join(downloads_dir, os.path.basename(final_path))
        os.rename(final_path, final_save)
    else:
        os.remove(final_path)

    return io.BytesIO(audio_bytes)
