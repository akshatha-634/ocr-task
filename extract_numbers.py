import cv2
import pytesseract
import re
import os

def extract_numbers(image_path):
    # Read image
    img = cv2.imread(image_path)
    
    # Resize image to improve OCR
    img = cv2.resize(img, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
    
    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # Denoise
    gray = cv2.GaussianBlur(gray, (5,5), 0)
    
    # Threshold
    _, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    
    # Extract text
    config = '--psm 6 --oem 3'
    text = pytesseract.image_to_string(thresh, config=config)
    
    # Extract numbers
    numbers = re.findall(r'\d+\.?\d*', text)
    
    return text, numbers

for filename in os.listdir('.'):
    if filename.endswith('.png') or filename.endswith('.jpg'):
        print(f"\nImage: {filename}")
        full_text, numbers = extract_numbers(filename)
        print(f"Extracted text:\n{full_text}")
        print(f"Numbers found: {numbers}")
