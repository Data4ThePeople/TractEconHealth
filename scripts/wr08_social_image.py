"""Social image for the work-rule post: the scatter plot with a title, one-line explainer and source drawn in.
1600x900 (16:9), which X, Bluesky and LinkedIn show without cropping. Writes posts/medicaid-work-rule-counties/images/social-scatter-1600x900.png."""
import os
from PIL import Image, ImageDraw, ImageFont

F = os.path.expanduser("~/.claude/d4tp-process/fonts/")
I = "posts/medicaid-work-rule-counties/images/"
W, H, M = 1600, 900, 56
TEXT, MUTED, BG = "#15181c", "#555d67", "#ffffff"

img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
title = ImageFont.truetype(F + "SchibstedGrotesk-Bold.ttf", 52)
sub = ImageFont.truetype(F + "Inter-Regular.ttf", 26)
foot = ImageFont.truetype(F + "Inter-Regular.ttf", 21)
d.text((M, 40), "The unemployment rate misses places with few jobs", font=title, fill=TEXT)
d.text((M, 108), "Each dot is a county in a state that expanded Medicaid. Owsley County, Ky., fails the unemployment test.", font=sub, fill=MUTED)

chart = Image.open(I + "02-scatter-two-tests.png").convert("RGB")
top, bottom = 160, H - 50
ch = bottom - top; cw = round(chart.width * ch / chart.height)
img.paste(chart.resize((cw, ch), Image.LANCZOS), ((W - cw) // 2, top))

d.text((M, H - 38), "Bureau of Labor Statistics, Nov. 2025 to Oct. 2026; Census Bureau, American Community Survey 2020-2024", font=foot, fill=MUTED)
d.text((W - M, H - 38), "Data 4 The People", font=ImageFont.truetype(F + "Inter-SemiBold.ttf", 21), fill=TEXT, anchor="la" if False else "ra")
img.save(I + "social-scatter-1600x900.png", optimize=True)
print("wrote", I + "social-scatter-1600x900.png", os.path.getsize(I + "social-scatter-1600x900.png") // 1024, "KB")
