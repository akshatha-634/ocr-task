# OCR Task Report - DevOps Approach
**Name:** Akshatha Poojari
**Role:** DevOps Intern
**Date:** 22nd April 2025

## Approach
- Used Python with OpenCV and Pytesseract (open-source) to extract numbers from receipt images
- Containerized the solution using Docker for portability and consistency
- No external APIs used — fully open-source tools only

## Tools Used
- Python 3.12
- OpenCV
- Pytesseract (Tesseract OCR engine)
- Docker

## Results

### receipt1.png
Numbers found: 209393, 77063, 56699085991791, 64608, 727617009, 7393.99, 66.00, 1010, 72858, 160602

### receipt2.png
Numbers found: 949-498-6669, 951, 92673, 62527, 668645, 66193, 1.76, 6.74, 24.97, 12.97, 46.44, 3.46, 49.90, 49.96, 9689, 629260639128

### receipt3.png
Numbers found: 1
⚠️ Low quality image — limited extraction possible

## Challenges
- receipt3.png was low resolution resulting in poor OCR accuracy
- Some numbers mixed with special characters required regex filtering
- Screenshot images have lower quality than original scans

## How to Run
```bash
docker build -t ocr-task .
docker run ocr-task
```
