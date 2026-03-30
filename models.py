from pydantic import BaseModel
from typing import Optional

class ClipRequest(BaseModel):
    rank: int
    start_timestamp: str
    end_timestamp: str
    duration_seconds: int
    clip_title: str
    viral_score: int
    viral_category: str
    why_it_works: str
    hook_caption: str
    cut_note: str
    source_video: Optional[str] = "TAYANGAN PALING KONTROVERSIAL DI TELEVISI INDONESIA.mp4"
