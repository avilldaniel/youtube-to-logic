import shutil

import yt_dlp
from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
async def health():
    return {
        "yt_dlp": yt_dlp.version.__version__,
        "ffmpeg": shutil.which("ffmpeg") is not None,
    }
