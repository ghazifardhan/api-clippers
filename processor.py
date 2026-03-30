import os
from moviepy import VideoFileClip, TextClip, CompositeVideoClip

def timestamp_to_seconds(timestamp_str: str) -> float:
    """Converts MM:SS or HH:MM:SS to seconds."""
    parts = list(map(int, timestamp_str.split(':')))
    if len(parts) == 2:
        return float(parts[0] * 60 + parts[1])
    elif len(parts) == 3:
        return float(parts[0] * 3600 + parts[1] * 60 + parts[2])
    return 0.0

def process_video_clip(
    source_path: str,
    start_time: str,
    end_time: str,
    hook_caption: str,
    output_path: str
):
    print(f"Processing {source_path} from {start_time} to {end_time}...")
    
    start_sec = timestamp_to_seconds(start_time)
    end_sec = timestamp_to_seconds(end_time)
    
    # Load clip
    video = VideoFileClip(source_path).subclipped(start_sec, end_sec)
    
    # Smart Crop to 9:16
    w, h = video.size
    target_ratio = 9/16
    current_ratio = w/h
    
    if current_ratio > target_ratio:
        # Video is too wide (horizontal) -> Crop sides
        new_w = h * target_ratio
        x_start = (w - new_w) / 2
        video = video.cropped(x1=x_start, y1=0, x2=x_start + new_w, y2=h)
    else:
        # Video is too tall (vertical already or square) -> Crop top/bottom
        new_h = w / target_ratio
        y_start = (h - new_h) / 2
        video = video.cropped(x1=0, y1=y_start, x2=w, y2=y_start + new_h)
    
    # Resize to a standard vertical height (e.g., 1080p height)
    video = video.resized(height=1080)
    
    # Add Caption (Hook) with a generic Linux font
    # try:
    #     # Use absolute path to the font in the fonts directory
    #     font_path = os.path.join(os.path.dirname(__file__), 'fonts', 'DejaVuSans-Bold.ttf')
        
    #     txt_clip = TextClip(
    #         text=hook_caption,
    #         font_size=70,
    #         color='white',
    #         method='caption',
    #         size=(int(video.w * 0.85), None),
    #         text_align='center',
    #         font=font_path,
    #         stroke_color='black',
    #         stroke_width=2
    #     ).with_duration(video.duration).with_position(('center', 0.15), relative=True)
        
    #     # Final composition
    #     result = CompositeVideoClip([video, txt_clip])
    # except Exception as e:
    #     print(f"Warning: Text overlay failed: {e}")
    #     # Fallback to no text if font/ImageMagick is still an issue
    #     result = video
    result = video

    # Write output
    result.write_videofile(output_path, codec="libx264", audio_codec="aac", fps=24, threads=4)
    print(f"Clip saved to {output_path}")
    return output_path
