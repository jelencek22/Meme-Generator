
from flask import Flask, render_template, request, send_from_directory
from PIL import Image, ImageDraw, ImageFont
import os
import uuid

app = Flask(__name__)

UPLOAD_FOLDER = "static/generated"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024


def get_font(size):
    font_paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf"
    ]

    for path in font_paths:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)

    return ImageFont.load_default()


def add_text(draw, image, text, position):
    if not text:
        return

    font_size = max(20, image.width // 10)
    font = get_font(font_size)

    # Besedilo prilagodimo širini slike.
    while font_size > 15:
        font = get_font(font_size)
        bbox = draw.textbbox((0, 0), text, font=font, stroke_width=2)

        if bbox[2] - bbox[0] <= image.width - 20:
            break

        font_size -= 2

    bbox = draw.textbbox((0, 0), text, font=font, stroke_width=2)
    text_width = bbox[2] - bbox[0]

    x = (image.width - text_width) // 2

    if position == "top":
        y = 10
    else:
        y = image.height - (bbox[3] - bbox[1]) - 20

    draw.text(
        (x, y),
        text,
        font=font,
        fill="white",
        stroke_width=3,
        stroke_fill="black"
    )


@app.route("/", methods=["GET", "POST"])
def index():
    meme_image = None

    if request.method == "POST":
        uploaded_file = request.files.get("image")

        if not uploaded_file or uploaded_file.filename == "":
            return render_template(
                "index.html",
                error="Najprej izberi sliko!"
            )

        try:
            image = Image.open(uploaded_file).convert("RGB")
        except Exception:
            return render_template(
                "index.html",
                error="Datoteka ni veljavna slika!"
            )

        top_text = request.form.get("top_text", "").upper()
        bottom_text = request.form.get("bottom_text", "").upper()

        draw = ImageDraw.Draw(image)

        add_text(draw, image, top_text, "top")
        add_text(draw, image, bottom_text, "bottom")

        filename = f"{uuid.uuid4().hex}.png"
        filepath = os.path.join(UPLOAD_FOLDER, filename)

        image.save(filepath, "PNG")
        meme_image = filename

    return render_template(
        "index.html",
        meme_image=meme_image
    )


@app.route("/download/<filename>")
def download(filename):
    return send_from_directory(
        app.config["UPLOAD_FOLDER"],
        filename,
        as_attachment=True
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
