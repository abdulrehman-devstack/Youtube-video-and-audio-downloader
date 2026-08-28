import os
from pathlib import Path
import time
from typing import Any, Dict
import uuid
import yt_dlp

DOWNLOAD_PATH = Path("./downloads")
DOWNLOAD_PATH.mkdir(exist_ok=True)


def cleanup_old_files(
    folder_path: Path = DOWNLOAD_PATH, max_age_seconds: int = 3600
):
    """Purani downloaded files ko delete karne ke liye"""
    now = time.time()
    folder = Path(folder_path)
    if folder.exists():
        for file_path in folder.iterdir():
            if file_path.is_file():
                if (now - file_path.stat().st_mtime) > max_age_seconds:
                    try:
                        file_path.unlink()
                    except Exception as e:
                        print(f"File delete karne mein error: {e}")


def download_youtube(
    url: str, format_type: str = "video", quality: str = "best"
):
    cleanup_old_files()

    try:
        unique_id = str(uuid.uuid4())[:8]

        clean_quality = str(quality).lower().replace("p", "").strip()

        if format_type == "audio":
            ydl_opts = {
                "format": "bestaudio/best",
                "postprocessors": [{
                    "key": "FFmpegExtractAudio",
                    "preferredcodec": "mp3",
                    "preferredquality": "192",
                }],
                "outtmpl": str(
                    DOWNLOAD_PATH / f"audio_{unique_id}.%(ext)s"
                ),
                "quiet": True,
                "no_warnings": True,
            }
        else:
            if clean_quality != "best" and clean_quality.isdigit():
                format_str = f"bestvideo[height<={clean_quality}]+bestaudio/best[height<={clean_quality}]/bestvideo+bestaudio/best"
            else:
                format_str = "bestvideo+bestaudio/best"

            ydl_opts = {
                "format": format_str,
                "outtmpl": str(
                    DOWNLOAD_PATH / f"video_{unique_id}.%(ext)s"
                ),
                "quiet": True,
                "no_warnings": True,
            }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:  # type: ignore
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)

            if format_type == "audio":
                filename = str(Path(filename).with_suffix(".mp3"))

            file_size = (
                os.path.getsize(filename) if os.path.exists(filename) else 0
            )

            return {
                "success": True,
                "filename": os.path.basename(filename),
                "filepath": filename,
                "file_size": file_size,
                "title": info.get("title", "Unknown"),
            }

    except Exception as e:
        return {"success": False, "error": str(e)}