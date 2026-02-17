
import os
import sys
import json
import subprocess
from PIL import Image, ImageDraw

def create_dummy_image(image_path, text="Hello World"):
    """Creates a simple image with text."""
    img = Image.new('RGB', (200, 50), color='white')
    d = ImageDraw.Draw(img)
    d.text((10, 10), text, fill=(0, 0, 0))
    img.save(image_path)
    print(f"Created dummy image at {image_path}")

def run_ocr_script(image_path, output_path):
    """Runs the OCR script on the image."""
    script_path = os.path.join(os.path.dirname(__file__), '..', 'ocr_extract.py')
    # Use the same python executable as this script
    cmd = [sys.executable, script_path, image_path, output_path]
    print(f"Running command: {' '.join(cmd)}")
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"Error running OCR script: {result.stderr}")
        sys.exit(1)
    print("OCR script completed successfully.")

def verify_output(output_path, expected_text_contain):
    """Verifies the output JSON contains expected data."""
    with open(output_path, 'r') as f:
        data = json.load(f)
    
    extracted_text = data.get('full_text', '').strip()
    print(f"Extracted text: '{extracted_text}'")
    
    if expected_text_contain in extracted_text:
        print("PASS: Extracted text contains expected content.")
    else:
        print(f"FAIL: Expected '{expected_text_contain}' in '{extracted_text}'")
        sys.exit(1)

    # Basic structure check
    if 'metrics' not in data:
        print("FAIL: 'metrics' key missing in output JSON.")
        sys.exit(1)
    
    print("PASS: Output JSON structure seems correct.")

    metrics = data['metrics']
    required_metrics = ['entropy', 'top_bigrams', 'top_trigrams', 'ratios']
    for m in required_metrics:
        if m not in metrics:
            print(f"FAIL: Missing metric '{m}'")
            sys.exit(1)
    
    print("PASS: New metrics found.")

def main():
    test_dir = os.path.dirname(os.path.abspath(__file__))
    image_path = os.path.join(test_dir, 'test_image.png')
    output_path = os.path.join(test_dir, 'test_output.json')
    
    # Clean up previous run
    if os.path.exists(image_path):
        os.remove(image_path)
    if os.path.exists(output_path):
        os.remove(output_path)

    try:
        create_dummy_image(image_path)
        run_ocr_script(image_path, output_path)
        verify_output(output_path, "Helloworld") # Allow for no space if OCR joins them or tight Kerning
    finally:
        # Cleanup
        if os.path.exists(image_path):
            os.remove(image_path)
        if os.path.exists(output_path):
            os.remove(output_path)

if __name__ == "__main__":
    main()
