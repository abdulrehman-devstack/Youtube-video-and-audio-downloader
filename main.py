from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from models import DownloadRequest
from utils import download_youtube

app = FastAPI(title="YouTube Downloader API")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Download Endpoint
@app.post("/download")
async def download(req: DownloadRequest):
    if "youtube.com" not in req.url and "youtu.be" not in req.url:
        raise HTTPException(status_code=400, detail="Invalid YouTube URL")
    
    result = download_youtube(
        url=req.url,
        format_type=req.format_type,
        quality=req.quality
    )
    
    if not result["success"]:
        raise HTTPException(status_code=500, detail=result["error"])
    
    return FileResponse(
        path=result["filepath"],
        filename=result["filename"],
        media_type="application/octet-stream"
    )

@app.get("/health")
def health():
    return {"status": "healthy"}
# static file displayed in the end
app.mount("/", StaticFiles(directory="static", html=True), name="static")