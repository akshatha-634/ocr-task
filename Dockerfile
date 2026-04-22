FROM python:3.12-slim

# Install tesseract
RUN apt-get update && apt-get install -y \
    tesseract-ocr \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# Install Python libraries
RUN pip install pytesseract pillow opencv-python

# Set working directory
WORKDIR /app

# Copy script and images
COPY . .

# Run script
CMD ["python3", "extract_numbers.py"]
