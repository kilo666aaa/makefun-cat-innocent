import os
from PIL import Image

os.makedirs("/output", exist_ok=True)
img = Image.open("makefun-cat-innocent-2026-12-25.jpg").convert("RGB")
img = img.resize((1024, 1024))
img.save("/output/entry.png", "JPEG", quality=90)
print("The Cat Clearly Did Not Knock Over That Mug")
