from fastapi import FastAPI, HTTPException
from typing import List
from models import ClipRequest, YouTubeDownloadRequest
from processor import process_video_clip, download_youtube_video
import os
import uuid

app = FastAPI(title="Video Clipper API")

@app.post("/clip")
def trigger_clip(request: ClipRequest):
    # Determine source video
    source_path = request.source_video
    if not os.path.exists(source_path):
        # Fallback to current directory check
        source_path = os.path.join(os.getcwd(), request.source_video)
        if not os.path.exists(source_path):
            raise HTTPException(status_code=404, detail=f"Source video {request.source_video} not found")
    
    # Unique output filename or based on title
    output_filename = f"clip_{request.rank}_{uuid.uuid4().hex[:8]}.mp4"
    output_path = os.path.join(os.getcwd(), output_filename)
    
    try:
        # Process clip
        process_video_clip(
            source_path=source_path,
            start_time=request.start_timestamp,
            end_time=request.end_timestamp,
            hook_caption=request.hook_caption,
            output_path=output_path,
            transcription_model=request.model
        )
        return {
            "status": "success",
            "output_file": output_path,
            "clip_details": {
                "title": request.clip_title,
                "duration": request.duration_seconds,
                "viral_score": request.viral_score
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/clip-bulk")
def trigger_clip_bulk(requests: List[ClipRequest]):
    results = []
    
    total = len(requests)
    for i, request in enumerate(requests):
        print(f"\n[Bulk Progress] {i+1}/{total} - Processing Clip: {request.clip_title}")
        # Determine source video
        source_path = request.source_video
        if not os.path.exists(source_path):
            # Fallback to current directory check
            source_path = os.path.join(os.getcwd(), request.source_video)
            if not os.path.exists(source_path):
                results.append({
                    "status": "error", 
                    "rank": request.rank, 
                    "message": f"Source video {request.source_video} not found"
                })
                continue
        
        # Unique output filename or based on title
        output_filename = f"clip_{request.rank}_{uuid.uuid4().hex[:8]}.mp4"
        output_path = os.path.join(os.getcwd(), output_filename)
        
        try:
            # Process clip
            process_video_clip(
                source_path=source_path,
                start_time=request.start_timestamp,
                end_time=request.end_timestamp,
                hook_caption=request.hook_caption,
                output_path=output_path,
                transcription_model=request.model
            )
            results.append({
                "status": "success",
                "output_file": output_path,
                "clip_details": {
                    "rank": request.rank,
                    "title": request.clip_title,
                    "duration": request.duration_seconds,
                    "viral_score": request.viral_score
                }
            })
        except Exception as e:
            results.append({
                "status": "error", 
                "rank": request.rank, 
                "message": str(e)
            })
            
    return {
        "status": "success",
        "processed_clips": results
    }

@app.post("/download-youtube-video")
def trigger_youtube_download(request: YouTubeDownloadRequest):
    try:
        output_path = download_youtube_video(
            url=request.url,
            output_filename=request.filename,
            browser=request.browser,
            po_token=request.po_token
        )
        return {
            "status": "success",
            "message": "Video downloaded successfully",
            "output_file": output_path
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to download video: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
