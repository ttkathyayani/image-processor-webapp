from flask import Flask, render_template, request
from PIL import Image
import os

app = Flask(__name__)

UPLOAD_FOLDER = 'static/uploads'
OUTPUT_FOLDER = 'static/output'

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/process', methods=['POST'])
def process():
    file = request.files['image']
    input_path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(input_path)

    img = Image.open(input_path)

    # Center crop (300x300)
    w, h = img.size
    crop = 300
    left = (w - crop) // 2
    top = (h - crop) // 2
    right = left + crop
    bottom = top + crop
    img = img.crop((left, top, right, bottom))

    # Flip horizontally
    img = img.transpose(Image.FLIP_LEFT_RIGHT)

    # Save as JPEG
    output_path = os.path.join(OUTPUT_FOLDER, 'output.jpg')
    img.convert("RGB").save(output_path, 'JPEG')

    return render_template('index.html', output_image=output_path)

if __name__ == '__main__':
    app.run(debug=True)
