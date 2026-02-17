#!/usr/bin/env python3
"""
Comprehensive Vigenère Cipher Decoder with Automatic Key Finding
Implements frequency analysis per key position for key length 7
"""
import json
from collections import Counter
import string

# English letter frequencies (as percentages)
ENGLISH_FREQ = {
    'a': 8.17, 'b': 1.29, 'c': 2.78, 'd': 4.25, 'e': 12.70, 'f': 2.23,
    'g': 2.02, 'h': 6.09, 'i': 6.97, 'j': 0.15, 'k': 0.77, 'l': 4.03,
    'm': 2.41, 'n': 6.75, 'o': 7.51, 'p': 1.93, 'q': 0.10, 'r': 5.99,
    's': 6.33, 't': 9.06, 'u': 2.76, 'v': 0.98, 'w': 2.36, 'x': 0.15,
    'y': 1.97, 'z': 0.07
}

def chi_squared(text):
    """Calculate chi-squared statistic against English frequencies"""
    if not text:
        return float('inf')

    text = text.lower()
    text_len = len(text)

    chi2 = 0
    for letter in string.ascii_lowercase:
        expected = ENGLISH_FREQ[letter] * text_len / 100.0
        actual = text.count(letter)
        if expected > 0:
            chi2 += (actual - expected) ** 2 / expected

    return chi2

def find_best_shift(ciphertext_column):
    """Find the best Caesar shift for a column using chi-squared test"""
    best_shift = 0
    best_score = float('inf')

    for shift in range(26):
        # Decrypt with this shift
        decrypted = ''
        for char in ciphertext_column:
            if char.isalpha():
                base = ord('A') if char.isupper() else ord('a')
                decrypted += chr((ord(char) - base - shift) % 26 + base)
            else:
                decrypted += char

        # Calculate chi-squared score
        score = chi_squared(decrypted)

        if score < best_score:
            best_score = score
            best_shift = shift

    return best_shift, best_score

def vigenere_decrypt(ciphertext, key):
    """Decrypt using Vigenère cipher with given key"""
    plaintext = []
    key = key.upper()
    key_index = 0

    for char in ciphertext:
        if char.isalpha():
            # Get the shift from the key
            shift = ord(key[key_index % len(key)]) - ord('A')

            # Decrypt the character
            if char.isupper():
                plaintext.append(chr((ord(char) - ord('A') - shift) % 26 + ord('A')))
            else:
                plaintext.append(chr((ord(char) - ord('a') - shift) % 26 + ord('a')))

            key_index += 1
        else:
            plaintext.append(char)

    return ''.join(plaintext)

def beaufort_decrypt(ciphertext, key):
    """Decrypt using Beaufort cipher with given key"""
    plaintext = []
    key = key.upper()
    key_index = 0

    for char in ciphertext:
        if char.isalpha():
            # Get the shift from the key
            shift = ord(key[key_index % len(key)]) - ord('A')

            # Beaufort decryption: P = (K - C) mod 26
            if char.isupper():
                plaintext.append(chr((shift - (ord(char) - ord('A'))) % 26 + ord('A')))
            else:
                plaintext.append(chr((shift - (ord(char) - ord('a'))) % 26 + ord('a')))

            key_index += 1
        else:
            plaintext.append(char)

    return ''.join(plaintext)

def find_vigenere_key(ciphertext, key_length):
    """Find Vigenère key using frequency analysis"""
    # Extract only alphabetic characters
    alpha_only = ''.join(c for c in ciphertext if c.isalpha())

    # Split into columns based on key position
    columns = [[] for _ in range(key_length)]
    for i, char in enumerate(alpha_only):
        columns[i % key_length].append(char)

    # Find best shift for each column
    key = []
    scores = []

    print(f"Finding key of length {key_length}...\n")

    for col_num, column in enumerate(columns):
        column_text = ''.join(column)
        shift, score = find_best_shift(column_text)
        key_char = chr(shift + ord('A'))
        key.append(key_char)
        scores.append(score)

        # Show sample decryption
        sample = ''.join([chr((ord(c.upper()) - ord('A') - shift) % 26 + ord('A'))
                         for c in column_text[:20] if c.isalpha()])
        print(f"Column {col_num + 1}: Shift = {shift:2d} ({key_char}) | χ² = {score:6.2f} | Sample: {sample}")

    key_string = ''.join(key)
    avg_score = sum(scores) / len(scores)

    print(f"\nRecovered Key: {key_string}")
    print(f"Average χ² score: {avg_score:.2f} (lower is better)\n")

    return key_string, avg_score

def validate_plaintext(text):
    """Check if decrypted text looks like valid English"""
    # Common English words that should appear
    common_words = ['the', 'and', 'for', 'are', 'but', 'not', 'you', 'all',
                   'can', 'had', 'her', 'was', 'one', 'our', 'out', 'with']

    text_lower = text.lower()
    word_count = sum(1 for word in common_words if f' {word} ' in f' {text_lower} ')

    # Check for single letter words (should be 'I' or 'a')
    single_letters = [w for w in text.split() if len(w) == 1 and w.isalpha()]
    valid_singles = sum(1 for w in single_letters if w.lower() in ['i', 'a'])

    # Check chi-squared for whole text
    chi2 = chi_squared(text)

    return {
        'common_word_hits': word_count,
        'single_letter_validity': f"{valid_singles}/{len(single_letters)}" if single_letters else "0/0",
        'chi_squared': chi2,
        'looks_valid': word_count >= 3 and chi2 < 100
    }

def main():
    # Read the ciphertext
    with open('notes/data/example_metadata.json', 'r') as f:
        data = json.load(f)

    ciphertext = data['full_text']

    print("=" * 70)
    print("VIGENÈRE CIPHER DECODER - AUTOMATIC KEY RECOVERY")
    print("=" * 70)
    print(f"\nCiphertext length: {len(ciphertext)} characters")
    print(f"First 100 chars: {ciphertext[:100]}...")
    print("\n" + "-" * 70 + "\n")

    # Try Vigenère with key length 7
    print("ATTEMPTING VIGENÈRE CIPHER (KEY LENGTH 7)")
    print("-" * 70)

    key, avg_score = find_vigenere_key(ciphertext, 7)
    plaintext_vigenere = vigenere_decrypt(ciphertext, key)

    print("DECRYPTED TEXT (Vigenère):")
    print("-" * 70)
    print(plaintext_vigenere[:500])
    print("\n[...]\n")
    print(plaintext_vigenere[-200:])
    print("\n" + "-" * 70 + "\n")

    # Validate the result
    validation = validate_plaintext(plaintext_vigenere)
    print("VALIDATION RESULTS:")
    print("-" * 70)
    print(f"Common words found: {validation['common_word_hits']}")
    print(f"Valid single letters: {validation['single_letter_validity']}")
    print(f"Chi-squared score: {validation['chi_squared']:.2f}")
    print(f"Looks like valid English: {validation['looks_valid']}")

    results = [{
        'method': 'vigenere',
        'key': key,
        'plaintext': plaintext_vigenere,
        'validation': validation,
        'key_length': 7,
        'avg_chi_squared': avg_score
    }]

    # If Vigenère doesn't look good, try Beaufort
    if not validation['looks_valid']:
        print("\n" + "=" * 70)
        print("ATTEMPTING BEAUFORT CIPHER (KEY LENGTH 7)")
        print("=" * 70 + "\n")

        plaintext_beaufort = beaufort_decrypt(ciphertext, key)

        print("DECRYPTED TEXT (Beaufort):")
        print("-" * 70)
        print(plaintext_beaufort[:500])
        print("\n[...]\n")
        print(plaintext_beaufort[-200:])
        print("\n" + "-" * 70 + "\n")

        validation_beaufort = validate_plaintext(plaintext_beaufort)
        print("VALIDATION RESULTS:")
        print("-" * 70)
        print(f"Common words found: {validation_beaufort['common_word_hits']}")
        print(f"Valid single letters: {validation_beaufort['single_letter_validity']}")
        print(f"Chi-squared score: {validation_beaufort['chi_squared']:.2f}")
        print(f"Looks like valid English: {validation_beaufort['looks_valid']}")

        results.append({
            'method': 'beaufort',
            'key': key,
            'plaintext': plaintext_beaufort,
            'validation': validation_beaufort,
            'key_length': 7,
            'avg_chi_squared': avg_score
        })

    # Save results
    with open('decoded/decode_results.json', 'w') as f:
        json.dump(results, f, indent=2)

    print("\n" + "=" * 70)
    print("Results saved to decoded/decode_results.json")
    print("=" * 70)

    return results

if __name__ == '__main__':
    main()
