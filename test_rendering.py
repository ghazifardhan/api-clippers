import os
from moviepy import TextClip, ColorClip, CompositeVideoClip

font_path1 = 'fonts/DejaVuSansCondensed-Bold.ttf'
font_path2 = 'fonts/DejaVuSans-Bold.ttf'
video_w, video_h = 606, 1080

def make_test_clip(font_p, use_padding=False):
    lines = ['BAYAR BUMBLE', 'RP500RB/BULAN']
    duration = 1.0
    font_size = 54
    padding_h = 18
    padding_v = 10
    line_spacing = 10
    
    line_clips = []
    start_y = 200
    for i, line in enumerate(lines):
        text_str = f" {line} " if use_padding else line
        txt = TextClip(text=text_str, font=font_p, font_size=font_size, color="black", method='label')
        
        bg_w = int(txt.w + padding_h * 2)
        bg_h = int(txt.h + padding_v * 2)
        bg = ColorClip(size=(bg_w, bg_h), color=(255,255,255)).with_duration(duration)
        
        comp = CompositeVideoClip([bg, txt.with_position('center')]).with_duration(duration)
        comp = comp.with_position(('center', start_y + i * (bg_h + line_spacing)))
        line_clips.append(comp)
        
    main_bg = ColorClip(size=(video_w, video_h), color=(0,0,0)).with_duration(duration)
    return CompositeVideoClip([main_bg] + line_clips).with_duration(duration)

try:
    c1 = make_test_clip(font_path1, False)
    c1.save_frame("render_test_condensed_nopad.png")
    
    c2 = make_test_clip(font_path2, False)
    c2.save_frame("render_test_regular_nopad.png")
    
    c3 = make_test_clip(font_path1, True)
    c3.save_frame("render_test_condensed_pad.png")
    print("Done generating test frames")
except Exception as e:
    print(f"Error: {e}")
