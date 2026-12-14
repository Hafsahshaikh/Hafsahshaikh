
from PIL import Image, ImageDraw, ImageFont

# Configuration
WIDTH, HEIGHT = 420, 60
TEXT = "hey, i'm Hafsah."
TEXT_COLOR = "#1f2328"
FONT_SIZE = 36
BG_COLOR = (255, 255, 255, 0)

TYPING_SPEED = 100  # milliseconds per character
CURSOR_BLINK = 450
OUTPUT = "greeting.gif"

# Load font
try:
    font = ImageFont.truetype("segoeuib.ttf", FONT_SIZE)
except OSError:
    try:
        font = ImageFont.truetype("arialbd.ttf", FONT_SIZE)
    except OSError:
        font = ImageFont.load_default()

frames = []
durations = []

def create_frame(text, cursor=True):
    image = Image.new("RGBA", (WIDTH, HEIGHT), BG_COLOR)
    draw = ImageDraw.Draw(image)

    x, y = 0, 5

    draw.text(
        (x, y),
        text,
        font=font,
        fill=TEXT_COLOR
    )

    if cursor:
        text_width = draw.textlength(text, font=font)
        cursor_x = int(x + text_width + 5)

        draw.rectangle(
            (cursor_x, 10, cursor_x + 2, 45),
            fill=TEXT_COLOR
        )

    return image

# Type each character
for i in range(1, len(TEXT) + 1):
    frames.append(create_frame(TEXT[:i]))
    durations.append(TYPING_SPEED)

# Blinking cursor after typing
for _ in range(4):
    frames.append(create_frame(TEXT, True))
    durations.append(CURSOR_BLINK)

    frames.append(create_frame(TEXT, False))
    durations.append(CURSOR_BLINK)

# Keep final text visible
frames.append(create_frame(TEXT, False))
durations.append(2500)

# Convert frames to GIF palette format
gif_frames = []

for frame in frames:
    rgba = frame.convert("RGBA")
    background = Image.new("RGBA", rgba.size, (255, 255, 255, 0))
    background.alpha_composite(rgba)

    # Quantize while preserving transparency
    alpha = background.getchannel("A")
    rgb = background.convert("RGB")

    palette_frame = rgb.quantize(colors=255)
    palette_frame = palette_frame.convert("RGBA")
    palette_frame.putalpha(alpha)

    gif_frames.append(palette_frame.convert("P", palette=Image.Palette.ADAPTIVE))

# Save animated GIF
gif_frames[0].save(
    OUTPUT,
    save_all=True,
    append_images=gif_frames[1:],
    duration=durations,
    loop=0,
    disposal=2,
    transparency=0
)

print(f"GIF created: {OUTPUT}")