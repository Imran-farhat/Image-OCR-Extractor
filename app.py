import os
os.environ["PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK"] = "True"
os.environ["FLAGS_use_mkldnn"] = "0"

from flask import Flask, request, jsonify, send_from_directory
from paddleocr import PaddleOCR
import numpy as np
import cv2
import sys


app = Flask(__name__)
@app.route('/')
def index():
    return send_from_directory('.', 'index.html')
# Simple old API — no det_model_name/rec_model_name
ocr = PaddleOCR(use_angle_cls=True, lang='en')


def preprocess(img):
    # Simple grayscale — best for dot matrix / thermal printed invoices
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # Mild denoise only — don't sharpen dot matrix, it breaks the dots
    denoised = cv2.fastNlMeansDenoising(gray, h=7)
    
    # Mild contrast stretch — helps faded dot print
    denoised = cv2.normalize(denoised, None, 0, 255, cv2.NORM_MINMAX)
    
    return cv2.cvtColor(denoised, cv2.COLOR_GRAY2BGR)


def resize_if_large(img):
    max_size = 1500
    h, w = img.shape[:2]
    if max(h, w) > max_size:
        scale = max_size / max(h, w)
        img = cv2.resize(img, None, fx=scale, fy=scale)
    return img


def run_ocr(img):
    img = resize_if_large(img)
    img = preprocess(img)
    result = ocr.ocr(img)

    if not result or not result[0]:
        return []

    lines = [line[1][0] for line in result[0] if line]
    return lines


@app.route('/ocr', methods=['POST'])
def ocr_api():
    file = request.files.get('file')
    if not file:
        return jsonify({"error": "No file provided"}), 400
    file_bytes = np.frombuffer(file.read(), np.uint8)
    img = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)
    if img is None:
        return jsonify({"error": "Invalid image"}), 400
    lines = run_ocr(img)
    return jsonify({"text": " ".join(lines), "lines": lines})


if __name__ == "__main__":
    if len(sys.argv) > 1:
        img = cv2.imread(sys.argv[1])
        if img is None:
            print(f"Error: Could not read '{sys.argv[1]}'")
            sys.exit(1)
        lines = run_ocr(img)
        print("\n--- Extracted Text ---")
        for line in lines:
            print(line)
        print("\n--- Full Text ---")
        print(" ".join(lines))
    else:
        app.run(host="0.0.0.0", port=5000)