#!/usr/bin/env python3
import sys
import argparse
import json
import collections
import statistics
import math
import re
from PIL import Image
import pytesseract

def calculate_index_of_coincidence(text):
    """Calculates the Index of Coincidence for the given text."""
    # Filter for alphabetic characters only and convert to uppercase
    clean_text = ''.join(c for c in text if c.isalpha()).upper()
    n = len(clean_text)
    if n <= 1:
        return 0.0
    
    counts = collections.Counter(clean_text)
    numerator = sum(count * (count - 1) for count in counts.values())
    denominator = n * (n - 1)
    
    return numerator / denominator

def analyze_text(text):
    """Analyzes the text for frequency, length, and other metrics."""
    # Frequency of each character (including non-alphabetic for robustness)
    char_frequency = collections.Counter(text)
    
    # Word extraction (simple split by whitespace)
    words = text.split()
    
    # Phrase extraction (split by newlines for now, could be more sophisticated)
    phrases = [line.strip() for line in text.splitlines() if line.strip()]
    
    # Longest and shortest words
    longest_word = max(words, key=len) if words else ""
    shortest_word = min(words, key=len) if words else ""
    
    # Longest and shortest phrases
    longest_phrase = max(phrases, key=len) if phrases else ""
    shortest_phrase = min(phrases, key=len) if phrases else ""
    
    # Index of Coincidence
    ic_value = calculate_index_of_coincidence(text)

    # Entropy
    entropy_value = calculate_entropy(text)

    # N-grams (bi-grams and tri-grams)
    clean_text = ''.join(c for c in text if c.isalpha()).upper()
    bigrams = collections.Counter([clean_text[i:i+2] for i in range(len(clean_text)-1)]).most_common(10)
    trigrams = collections.Counter([clean_text[i:i+3] for i in range(len(clean_text)-2)]).most_common(10)

    # Ratios
    vowels = set("AEIOU")
    consonants = set("BCDFGHJKLMNPQRSTVWXYZ")
    num_vowels = sum(1 for c in clean_text if c in vowels)
    num_consonants = sum(1 for c in clean_text if c in consonants)
    
    num_alpha = sum(1 for c in text if c.isalpha())
    num_digit = sum(1 for c in text if c.isdigit())
    num_space = sum(1 for c in text if c.isspace())
    total_chars = len(text)
    num_symbol = total_chars - num_alpha - num_digit - num_space

    return {
        "full_text": text,
        "metrics": {
            "character_frequency": dict(char_frequency),
            "word_count": len(words),
            "longest_word": longest_word,
            "shortest_word": shortest_word,
            "longest_phrase": longest_phrase,
            "shortest_phrase": shortest_phrase,
            "index_of_coincidence": ic_value,
            "entropy": entropy_value,
            "top_bigrams": dict(bigrams),
            "top_trigrams": dict(trigrams),
            "ratios": {
                "vowel_consonant_ratio": num_vowels / num_consonants if num_consonants > 0 else 0,
                "alpha_digit_symbol_ratio": {
                    "alpha": num_alpha / total_chars if total_chars > 0 else 0,
                    "digit": num_digit / total_chars if total_chars > 0 else 0,
                    "symbol": num_symbol / total_chars if total_chars > 0 else 0
                }
            }
        }
    }

def calculate_entropy(text):
    """Calculates Shannon entropy."""
    if not text:
        return 0.0
    counts = collections.Counter(text)
    length = len(text)
    return -sum((count / length) * math.log2(count / length) for count in counts.values())

def main():
    parser = argparse.ArgumentParser(description="Extract text from an image and analyze it for decoding tasks.")
    parser.add_argument("image_path", help="Path to the image file (png, jpeg, jpg)")
    parser.add_argument("output_path", help="Path to the output JSON file")
    
    args = parser.parse_args()
    
    try:
        image = Image.open(args.image_path)
    except Exception as e:
        print(f"Error opening image: {e}", file=sys.stderr)
        sys.exit(1)
        
    try:
        # Perform OCR
        extracted_text = pytesseract.image_to_string(image)
    except Exception as e:
        print(f"Error performing OCR: {e}", file=sys.stderr)
        # Check if tesseract is installed
        print("Ensure 'tesseract' is installed on your system and in your PATH.", file=sys.stderr)
        sys.exit(1)

    # Analyze extracted text
    analysis_result = analyze_text(extracted_text)
    
    # Write to JSON file
    try:
        with open(args.output_path, 'w', encoding='utf-8') as f:
            json.dump(analysis_result, f, indent=4, ensure_ascii=False)
        print(f"Successfully extracted and analyzed text. Result saved to {args.output_path}")
    except Exception as e:
        print(f"Error writing output file: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
