import sys
import traceback
from moviepy import TextClip, ColorClip, CompositeVideoClip

def test_hook():
    print("Starting test")
    font_path = 'fonts/DejaVuSansCondensed-Bold.ttf'
    lines = [
        'BAYAR BUMBLE PREMIUM',
        'RP500RB/BULAN, MATCH',
        'SAMA PERSONAL',
        'TRAINER... TERUS',
        'MINTA SARAN KE ERWIN',
        '💀'
    ]
    
    video_w, video_h = 606, 1080
    padding_h, padding_v = 18, 10
    font_size = 54
    
    clips_to_test = []
    for line in lines:
        line = line.strip()
        print(f"Testing: {line}")
        try:
            txt = TextClip(text=line, font=font_path, font_size=font_size, color="black", method='label')
            txt_img = txt.get_frame(0)
            txt_mask = txt.mask.get_frame(0) if txt.mask else None
            print(f"  Txt size: {txt.size}, img: {txt_img.shape}, mask: {txt_mask.shape if txt_mask is not None else None}")
            
            bg_w = int(txt.w + padding_h*2)
            bg_h = int(txt.h + padding_v*2)
            bg = ColorClip(size=(bg_w, bg_h), color=(255,255,255)).with_duration(1.5)
            
            comp = CompositeVideoClip([bg, txt.with_position('center')]).with_duration(1.5)
            comp_img = comp.get_frame(0)
            print(f"  Comp size: {comp.size}, img: {comp_img.shape}")
            clips_to_test.append(comp)
        except Exception as e:
            print(f"  Error: {e}")

    print("Testing main video composite")
    main_bg = ColorClip(size=(video_w, video_h), color=(0,0,0)).with_duration(1.5)
    for i, c in enumerate(clips_to_test):
        c = c.with_position('center')
        try:
            m = CompositeVideoClip([main_bg, c]).with_duration(1.5)
            f = m.get_frame(0)
            print(f"  Main Comp {i} img shape:", f.shape)
        except Exception as e:
            print(f"  Main Comp {i} ERROR:", e)

test_hook()
