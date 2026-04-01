import os
import yt_dlp
import whisper
import tempfile
import imageio_ffmpeg
import requests
import base64
import json
import math
import re
from moviepy import VideoFileClip, TextClip, CompositeVideoClip, ColorClip

# Ensure ffmpeg is in the PATH for Whisper
# (Handled via symlink in venv/bin/ffmpeg for robustness)

# Global variable for lazy-loading the Whisper model
_whisper_model = None

def get_whisper_model():
    """Returns the globally loaded Whisper model, loading it if necessary."""
    global _whisper_model
    if _whisper_model is None:
        print("Loading Whisper model (small, CPU offload)...")
        # Offloading to CPU to avoid VRAM contention with Ollama/Gemma on 4GB GPU.
        _whisper_model = whisper.load_model("small", device="cpu")
    return _whisper_model

def timestamp_to_seconds(timestamp_str: str) -> float:
    """Converts MM:SS or HH:MM:SS to seconds."""
    parts = list(map(int, timestamp_str.split(':')))
    if len(parts) == 2:
        return float(parts[0] * 60 + parts[1])
    elif len(parts) == 3:
        return float(parts[0] * 3600 + parts[1] * 60 + parts[2])
    return 0.0

def split_text_to_lines(text, max_chars=18):
    """Splits text into multiple lines for hook overlays."""
    words = text.split()
    lines = []
    current_line = ""
    for word in words:
        if not current_line:
            current_line = word
        elif len(current_line) + len(word) + 1 <= max_chars:
            current_line += " " + word
        else:
            lines.append(current_line)
            current_line = word
    if current_line:
        lines.append(current_line)
    return lines

def create_cover_hook(hook_text, video_w, video_h, font_path, duration=1.5):
    """Creates a stylized hook overlay as a list of clips."""
    # Sanitize Hook Text (Remove Emojis)
    hook_text = re.sub(r'[^\x00-\x7F]+', ' ', hook_text) # Keep ASCII, replace rest with space
    hook_text = hook_text.strip()
    
    if not hook_text:
        return []
    
    # Split text into lines (max 15 chars to prevent very wide blocks on vertical videos)
    lines = split_text_to_lines(hook_text.upper(), max_chars=14)
    
    # Text style - proportional to video height for robustness
    font_size = int(video_h * 0.040)  # Slightly smaller to ensure fit
    bg_color = (255, 255, 255) # White
    txt_color = "black"
    padding_h = int(video_w * 0.04) 
    
    # HARDCODE line height relative to font_size to prevent ImageMagick under-reporting height and causing overlaps
    bg_h = int(font_size * 1.8)
    line_spacing = int(video_h * 0.015) 
    
    line_clips = []
    
    # Calculate vertical offset to center the block
    total_h = (len(lines) * bg_h) + ((len(lines) - 1) * line_spacing)
    start_y = (video_h - total_h) / 2
    
    for i, line in enumerate(lines):
        if not line.strip():
            continue
            
        print(f"Creating hook line: '{line}'")
        # Pad with spaces to prevent ImageMagick side-cropping
        padded_line = f" {line.strip()} "
        
        # Step 1: Temporarily use label to find the exact text width
        try:
            temp_txt = TextClip(
                text=padded_line,
                font=font_path,
                font_size=font_size,
                method='label'
            )
            bg_w = int(temp_txt.w + (padding_h * 2))
            if bg_w < 50: bg_w = 100
            
            # Step 2: Render fully integrated box using 'caption'
            # Captions in ImageMagick enforce arbitrary box bounds Without clipping the ascenders vertically
            line_clip = TextClip(
                text=padded_line,
                font=font_path,
                font_size=font_size,
                color=txt_color,
                bg_color="white",
                size=(bg_w, bg_h),
                method='caption'
            ).with_duration(duration)
        except Exception as e:
            print(f"Error creating unified TextClip for line '{line}': {e}")
            line_clip = ColorClip(size=(int(video_w*0.5), bg_h), color=(255,255,255)).with_duration(duration)
            
        # Position the line
        line_y = start_y + (i * (bg_h + line_spacing))
        line_clip = line_clip.with_position(('center', line_y)).with_start(0)
        
        line_clips.append(line_clip)
        
    # --- Quote Icon ---
    quote_size = int(video_h * 0.07) 
    quote_txt_str = "\"" # Use standard quote
    
    try:
        quote_clip = TextClip(
            text=quote_txt_str,
            font=font_path,
            font_size=int(quote_size * 1.5),
            color="white",
            bg_color="#00CCCC", # Cyan native background
            size=(quote_size, quote_size),
            method='caption'
        ).with_duration(duration)
        
        qt_img = quote_clip.get_frame(0)
        if not quote_clip.size or quote_clip.size[0] <= 0 or qt_img.shape[0] == 0 or qt_img.shape[1] == 0:
             print("Warning: Quote text rendered empty array. Using fallback placeholder.")
             quote_clip = ColorClip(size=(quote_size, quote_size), color=(0, 204, 204)).with_duration(duration)
    except Exception as e:
        print(f"Error creating Quote TextClip: {e}")
        quote_clip = ColorClip(size=(quote_size, quote_size), color=(0, 204, 204)).with_duration(duration)
    
    # Position quote icon: to the top left of the whole block
    if line_clips:
        try:
            first_clip = line_clips[0]
            # Ensure clip size is computed
            _ = first_clip.size
            if first_clip.size and first_clip.size[0] > 0:
                block_x = (video_w - first_clip.size[0]) / 2
            else:
                block_x = (video_w - 200) / 2 # fallback
                
            quote_x = block_x - (quote_size / 2)
            quote_y = start_y - (quote_size / 2)
            
            # CRITICAL FIX: MoviePy crashes with broadcasting errors if a clip's 
            # position is so far negative that its right edge is <= 0
            if quote_x + quote_size <= 0:
                quote_x = 1 # Force it slightly on-screen
            
            quote_clip = quote_clip.with_position((quote_x, quote_y)).with_start(0)
            line_clips.append(quote_clip)
        except Exception as e:
            print(f"Error positioning quote icon: {e}")
            # Still append it but center it as fallback
            quote_clip = quote_clip.with_position(('center', max(1, start_y - quote_size))).with_start(0)
            line_clips.append(quote_clip)
        
    return line_clips

def process_video_clip(
    source_path: str,
    start_time: str,
    end_time: str,
    hook_caption: str,
    output_path: str,
    transcription_model: str = "whisper"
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
    
    # libx264 requires width and height to be divisible by 2
    # If odd (e.g., 607), we crop 1 pixel to make it even (606).
    w, h = video.size
    new_w = w if w % 2 == 0 else w - 1
    new_h = h if h % 2 == 0 else h - 1
    
    if (new_w, new_h) != (w, h):
        print(f"Adjusting odd dimensions from {w}x{h} to {new_w}x{new_h}...")
        video = video.cropped(x1=0, y1=0, x2=new_w, y2=new_h)
    
    # --- STT Subtitle Generation ---
    final_video = video
    temp_audio_path = None
    
    try:
        # 1. Create a temporary audio file for Whisper
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as temp_audio:
            temp_audio_path = temp_audio.name
            
        print("Extracting audio for transcription...")
        video.audio.write_audiofile(temp_audio_path, logger=None, fps=16000) # Whisper works best at 16kHz
        
        # 2. Transcribe the audio
        model = get_whisper_model()
        if transcription_model == "ollama":
            print(f"Transcribing with Ollama (model: gemma:7b)...")
            result = transcribe_with_ollama(temp_audio_path, model_name="gemma:7b")
        else:
            print("Transcribing with Whisper (word-level, indonesian, small model)...")
            result = model.transcribe(
                temp_audio_path, 
                word_timestamps=True, 
                language='id', 
                initial_prompt="Ini adalah video pendek dalam Bahasa Indonesia. Harap sertakan tanda baca yang benar.",
                beam_size=5
            )
        
        # 3. Create Subtitle TextClips
        subtitle_clips = [video]
        font_path = os.path.join(os.path.dirname(__file__), 'fonts', 'DejaVuSans-Bold.ttf')
        # Use full bold rather than condensed to avoid bounding-box overlap bugs in ImageMagick
        hook_font_path = os.path.join(os.path.dirname(__file__), 'fonts', 'DejaVuSans-Bold.ttf')
        
        # --- Add Cover Hook (1.5s) ---
        if hook_caption:
            print(f"Creating hook cover overlay: {hook_caption}")
            hook_overlays = create_cover_hook(
                hook_text=hook_caption,
                video_w=video.w,
                video_h=video.h,
                font_path=hook_font_path,
                duration=1.5
            )
            subtitle_clips.extend(hook_overlays)
        
        print(f"Found {len(result['segments'])} segments. Overlaying...")
        
        for segment in result['segments']:
            start = segment['start']
            end = segment['end']
            text = segment['text'].strip()

            # Appending a newline and a space avoids clipping of descenders (g, j, p, q, y)
            # and ensures there is enough room for the stroke.
            text_padded = text.strip() + "\n "

            
            if not text:
                continue
                
            txt_clip = TextClip(
                text=text_padded,
                font_size=30,
                color='#FCBE11',
                method='caption',
                size=(int(video.w * 0.8), None),
                text_align='center',
                font=font_path,
                stroke_color='black',
                stroke_width=2.0
            ).with_start(start).with_duration(end - start).with_position(('center', 0.7), relative=True)
            
            subtitle_clips.append(txt_clip)
            
        # 4. Composite the video with all subtitle segments
        final_video = CompositeVideoClip(subtitle_clips)
        
    except Exception as e:
        print(f"Warning: STT Subtitles failed: {e}")
        final_video = video
    finally:
        # Clean up the temporary audio file
        if temp_audio_path and os.path.exists(temp_audio_path):
            os.remove(temp_audio_path)

    # Write output
    print(f"Rendering final video ({final_video.w}x{final_video.h}) to {output_path}...")
    final_video.write_videofile(
        output_path,
        codec="libx264",
        audio_codec="aac",
        fps=24,
        threads=4,
        pixel_format="yuv420p",
        ffmpeg_params=[
            "-pix_fmt", "yuv420p", # Redundant but ensures conversion before profile check
            "-movflags", "+faststart"
        ]
    )
    print(f"Clip saved to {output_path}")
    return output_path

def download_youtube_video(url: str, output_filename: str = "source_video.mp4", browser: str = None, po_token: str = None) -> str:
    """Downloads a YouTube video to the specified filename with anti-bot measures."""
    print(f"Downloading YouTube video from {url} to {output_filename}...")
    
    ydl_opts = {
        'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
        'outtmpl': output_filename,
        'overwrites': True,
        'quiet': False, # Increased logging for debugging
        'no_warnings': False,
        'nocheckcertificate': True,
        'extractor_args': {
            'youtube': {
                'player_client': ['ios', 'android', 'web', 'mweb'],
                'player_skip': ['web-safari'], # Skip problematic player
            }
        },
        'http_headers': {
            'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.9',
            'Referer': 'https://www.youtube.com/',
        }
    }
    
    if po_token:
        print("Using provided po_token...")
        ydl_opts['extractor_args']['youtube']['po_token'] = [po_token]
    
    if browser:
        print(f"Extracting cookies from browser: {browser}...")
        ydl_opts['cookiesfrombrowser'] = (browser,)
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        print(f"Download complete: {output_filename}")
        return os.path.abspath(output_filename)
    except Exception as e:
        print(f"Error downloading YouTube video: {e}")
        raise e

def transcribe_with_ollama(audio_path, model_name="gemma:7b"):
    """
    Transcribes audio using a local Ollama model (Hybrid Approach).
    Since Gemma (and most Ollama models) are text-only, we use Whisper 
    as the 'ears' and Gemma as the 'brain' to refine and punctuate the text.
    """
    # 1. Use Whisper to get raw Indonesian text (since Gemma can't hear)
    whisper_model = get_whisper_model()
    print("Ollama Hybrid: Getting raw Indonesian text from Whisper (small model)...")
    raw_result = whisper_model.transcribe(
        audio_path, 
        language='id', 
        initial_prompt="Ini adalah video pendek TikTok/Shorts dalam Bahasa Indonesia.",
        beam_size=5
    )
    raw_text = raw_result.get("text", "").strip()
    
    if not raw_text:
        return {"segments": []}
        
    print(f"Ollama Hybrid: Refining text with {model_name}...")
    
    # 2. Refine the Indonesian text into punchy, social-media-style captions
    payload = {
        "model": model_name,
        "prompt": (
            "You are a subtitle specialist for viral Indonesian short videos. "
            "FIX only the punctuation and obvious grammar errors in the provided Indonesian transcription. "
            "STAY STRICTLY LITERAL to the original speech. DO NOT add new info or hallucinate. "
            "Remove filler words (anu, kayak, terus) but keep the original meaning intact. "
            "Output ONLY the refined Indonesian text.\n\n"
            f"Raw Text: {raw_text}"
        ),
        "stream": False
    }
    
    try:
        response = requests.post("http://localhost:11434/api/generate", json=payload, timeout=60)
        response.raise_for_status()
        full_text = response.json().get("response", "").strip()
        print(f"DEBUG: Ollama Full Text: '{full_text}'")
        
        # Fallback if refined text is empty
        if not full_text: 
            full_text = raw_text
            
        # 3. Split refined text into segments
        # Since the LLM doesn't give us word-level timestamps, we estimate them based on segment duration.
        words = full_text.split()
        segments = []
        words_per_segment = 8
        
        # Estimate total duration using ffmpeg or audio file info
        import wave
        with wave.open(audio_path, "rb") as wav:
            frames = wav.getnframes()
            rate = wav.getframerate()
            duration = frames / float(rate)
            
        num_segments = math.ceil(len(words) / words_per_segment)
        if num_segments == 0: return {"segments": []}
        
        duration_per_segment = duration / num_segments
        
        for i in range(num_segments):
            chunk_words = words[i*words_per_segment : (i+1)*words_per_segment]
            segments.append({
                "start": i * duration_per_segment,
                "end": (i+1) * duration_per_segment,
                "text": " ".join(chunk_words)
            })
            
        return {"segments": segments}
    except Exception as e:
        print(f"Ollama Transcription Error: {e}")
        return {"segments": []}
