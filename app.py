from flask import Flask, request, render_template, render_template_string
from PIL import Image
import os

app = Flask(__name__)

def resize_image(image, new_width=100):
    width, height = image.size
    aspect_ratio = height / width
    new_height = int(aspect_ratio * new_width * 0.55)  # Adjust for characters' aspect ratio
    return image.resize((new_width, new_height))

def grayify(image):
    return image.convert("L")

def pixels_to_ascii(image, ascii_chars):
    pixels = image.getdata()
    ascii_str = "".join([ascii_chars[min(pixel // (256 // len(ascii_chars)), len(ascii_chars) - 1)] for pixel in pixels])
    return ascii_str

def image_to_ascii(image_path, ascii_chars, new_width=100):
    try:
        with Image.open(image_path) as image:
            image = resize_image(image, new_width)
            image = grayify(image)
            ascii_str = pixels_to_ascii(image, ascii_chars)
            img_width = image.width
            ascii_str_len = len(ascii_str)
            ascii_img = "\n".join([ascii_str[index: index + img_width] for index in range(0, ascii_str_len, img_width)])
    except Exception as e:
        print(e)
        return None
    os.remove(image_path)
    return ascii_img

@app.route('/')
def upload_file():
    return render_template('Artscii.html')

@app.route('/convert', methods=['POST'])
def convert_file():
    file = request.files['file']
    ascii_chars = request.form['ascii_chars']
    if file and ascii_chars:
        filename = file.filename
        file.save(filename)
        ascii_art = image_to_ascii(filename, ascii_chars, new_width=100)
        return render_template('Artscii', ascii_art=ascii_art)
    return "Invalid input. Please try again!"

if __name__ == "__main__":
    app.run(debug=True)
