import os
from moviepy import TextClip, ColorClip, CompositeVideoClip

font_path = os.path.join(os.path.dirname(__file__), 'fonts', 'DejaVuSans-Bold.ttf')

line = "BAYAR BUMBLE PREMIUM"
video_h = 1080
font_size = int(video_h * 0.040)
padding_h = 40
bg_h = int(font_size * 1.8)

print(f"Font size: {font_size}, Bg height: {bg_h}")

# Step 1: Get tight width
temp = TextClip(line, font=font_path, font_size=font_size, method='label')
bg_w = int(temp.w + (padding_h * 2))

# Step 2: Render full box using caption
box = TextClip(
    text=line,
    font=font_path,
    font_size=font_size,
    color="black",
    bg_color="white",
    method="caption",
    size=(bg_w, bg_h)
    # text_align='center' removed because caption auto-centers when there's excess space? Or we can keep it
)

# test saving frame
box.save_frame("box_test.png", t=0)
print(f"Box size: {box.size}")
