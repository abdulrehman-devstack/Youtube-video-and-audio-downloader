from pydantic import BaseModel
from typing import Optional

from pydantic import BaseModel

class DownloadRequest(BaseModel):
    url: str
    format_type: str = "video"
    quality: str = "best""best"  

class DownloadResponse(BaseModel):
    status: str
    message: str
    filename: Optional[str] = None
    file_size: Optional[int] = None