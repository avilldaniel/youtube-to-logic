import asyncio
import re
import shutil
import tempfile
from pathlib import Path

import yt_dlp
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel, field_validator
from starlette.background import BackgroundTask

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r"^chrome-extension://.*$",
    allow_methods=["*"],
    allow_headers=["*"],
)

_VIDEO_ID_RE = re.compile(r"^[A-Za-z0-9_-]{11}$")


class DownloadRequest(BaseModel):
    video_id: str

    @field_validator("video_id")
    @classmethod
    def validate_video_id(cls, v: str) -> str:
        if not _VIDEO_ID_RE.match(v):
            raise ValueError(
                "video_id must be exactly 11 characters [A-Za-z0-9_-]"
            )
        return v


def _download_mp3(video_id: str, tmp_dir: str) -> Path:
    url = f"https://www.youtube.com/watch?v={video_id}"
    opts = {
        "format": "bestaudio/best",
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "128",
            }
        ],
        "outtmpl": f"{tmp_dir}/{video_id}.%(ext)s",
        "quiet": True,
        "no_warnings": True,
    }

    with yt_dlp.YoutubeDL(opts) as ydl:
        ydl.extract_info(url, download=True)

    mp3_path = Path(tmp_dir) / f"{video_id}.mp3"
    if not mp3_path.exists():
        raise FileNotFoundError("MP3 file was not created after postprocessing")
    return mp3_path


@app.get("/health")
async def health():
    return {
        "yt_dlp": yt_dlp.version.__version__,
        "ffmpeg": shutil.which("ffmpeg") is not None,
    }


@app.post("/download")
async def download(req: DownloadRequest):
    tmp_dir = tempfile.mkdtemp()
    try:
        mp3_path = await asyncio.to_thread(_download_mp3, req.video_id, tmp_dir)
    except yt_dlp.utils.DownloadError as e:
        shutil.rmtree(tmp_dir, ignore_errors=True)
        raise HTTPException(status_code=400, detail=str(e))
    except FileNotFoundError as e:
        shutil.rmtree(tmp_dir, ignore_errors=True)
        raise HTTPException(status_code=500, detail=str(e))
    except Exception as e:
        shutil.rmtree(tmp_dir, ignore_errors=True)
        raise HTTPException(status_code=500, detail=str(e))

    return FileResponse(
        path=mp3_path,
        media_type="audio/mpeg",
        filename=f"{req.video_id}.mp3",
        background=BackgroundTask(shutil.rmtree, tmp_dir, True),
    )