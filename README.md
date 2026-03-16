# Image OCR Extractor

A Flask-based web application that extracts text from images (like invoices and receipts) using PaddleOCR.

## Features

- **PaddleOCR Integration**: Automatically detects and recognizes text from uploaded images.
- **Image Preprocessing**: Built-in OpenCV-based image preprocessing (grayscale conversion, denoising, contrast stretching) optimized for dot matrix and thermal prints.
- **RESTful API**: Exposes an `/ocr` POST endpoint that accepts image uploads and returns extracted lines of text in JSON format.
- **Web UI**: Includes a simple `index.html` interface for uploading directly via the browser.

## Requirements

Ensure you have Python installed, then install the dependencies:

```bash
pip install flask paddlepaddle paddleocr opencv-python numpy
```

## Running the App

Start the Flask application:

```bash
python app.py
```

The application will be available at `http://localhost:5000/`. You can use the web interface or interact with the API directly.

## Usage

### Endpoint: `/ocr`

- **Method**: `POST`
- **Body**: `multipart/form-data` containing the image file under the key `file`.

**Example cURL**:
```bash
curl -X POST -F "file=@/path/to/invoice.jpg" http://localhost:5000/ocr
```

## CLI Mode

You can also run the script directly from the command line on a single image without starting the Flask server:

```bash
python app.py path_to_your_image.jpg
```
