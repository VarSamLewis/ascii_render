from PIL import Image, ImageFont, ImageDraw


def render_ascii_word(text, font_size=15):
    try:
        font = ImageFont.truetype("arial.ttf", font_size)
    except:
        font = ImageFont.load_default()

    bbox = font.getbbox(text)
    left, top, right, bottom = int(bbox[0]), int(bbox[1]), int(bbox[2]), int(bbox[3])
    width = right - left
    height = bottom - top

    image = Image.new("1", (width, height), 1)
    draw = ImageDraw.Draw(image)
    draw.text((-left, -top), text, font=font, fill=0)

    data = list(image.getdata())
    non_empty_rows = [
        y for y in range(height) if any(data[y * width + x] == 0 for x in range(width))
    ]
    if non_empty_rows:
        top, bottom = min(non_empty_rows), max(non_empty_rows) + 1
        image = image.crop((0, top, width, bottom))
        height = bottom - top
        width = image.width
        data = list(image.getdata())

    ink_cols = [
        x for x in range(width) if any(data[y * width + x] == 0 for y in range(height))
    ]
    if ink_cols:
        left = min(ink_cols)
        image = image.crop((left, 0, width, height))
        width = image.width
        data = list(image.getdata())

    for y in range(height):
        line = ""
        for x in range(width):
            pixel = image.getpixel((x, y))
            char = "." if pixel == 0 else " "
            line += char
        print(line.rstrip())


if __name__ == "__main__":
    render_ascii_word("Microslop")
