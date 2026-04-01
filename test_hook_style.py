import os
import sys
from moviepy import TextClip, CompositeVideoClip, ColorClip

# Path to fonts
font_path = os.path.join(os.getcwd(), 'fonts', 'DejaVuSansCondensed-Bold.ttf')

def split_to_lines(text, max_chars=20):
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

def create_hook_test(hook_text, output_file="hook_test.png"):
    video_w, video_h = 540, 960
    duration = 1.5
    
    lines = split_to_lines(hook_text.upper(), max_chars=18)
    
    font_size = 40
    bg_color = (255, 255, 255) # White
    txt_color = "black"
    padding_h = 30
    padding_v = 15
    line_spacing = 15
    
    line_clips = []
    
    # Calculate vertical offset to center the block
    total_h = (len(lines) * (font_size + (padding_v * 2))) + ((len(lines) - 1) * line_spacing)
    start_y = (video_h - total_h) / 2
    
    for i, line in enumerate(lines):
        # Create text clip
        txt = TextClip(
            text=line,
            font=font_path,
            font_size=font_size,
            color=txt_color,
            method='label'
        ).with_duration(duration)
        
        # Create background rectangle
        bg_w = txt.w + (padding_h * 2)
        bg_h = txt.h + (padding_v * 2)
        # Manually create a slightly larger white box
        bg = ColorClip(size=(int(bg_w), int(bg_h)), color=bg_color).with_duration(duration)
        
        # Composite text on background
        line_clip = CompositeVideoClip([bg, txt.with_position('center')]).with_duration(duration)
        
        # Position the line
        line_y = start_y + (i * (bg_h + line_spacing))
        line_clip = line_clip.with_position(('center', line_y)).with_start(0)
        
        line_clips.append(line_clip)
        
    # --- Quote Icon ---
    quote_size = 50
    quote_bg_color = (0, 204, 204) # Cyan
    quote_bg = ColorClip(size=(quote_size, quote_size), color=quote_bg_color).with_duration(duration)
    
    quote_txt = TextClip(
        text="“",
        font=font_path,
        font_size=70,
        color="white",
        method='label'
    ).with_duration(duration)
    
    quote_clip = CompositeVideoClip([quote_bg, quote_txt.with_position('center')]).with_duration(duration)
    
    # Position quote icon: to the top left of the whole block
    if line_clips:
        # Find the x of the center-aligned lines
        # line_clips[0] is centered, so x = (video_w - line_clips[0].w) / 2
        first_line_w = line_clips[0].w
        block_x = (video_w - first_line_w) / 2
        
        quote_x = block_x - (quote_size / 2)
        quote_y = start_y - (quote_size / 2)
        
        quote_clip = quote_clip.with_position((quote_x, quote_y)).with_start(0)
        line_clips.append(quote_clip)
    
    # Create final composite for testing
    # Using a dark gray background to see the white boxes
    base = ColorClip(size=(video_w, video_h), color=(50, 50, 50)).with_duration(duration)
    final = CompositeVideoClip([base] + line_clips)
    
    print(f"Saving frame to {output_file}...")
    final.save_frame(output_file)

if __name__ == "__main__":
    test_text = "TERNYATA INI ALASAN VIEWS TIKTOK SELALU STUCK DI 200!!!"
    if len(sys.argv) > 1:
        test_text = sys.argv[1]
    create_hook_test(test_text)
