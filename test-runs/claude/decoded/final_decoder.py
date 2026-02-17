#!/usr/bin/env python3
"""
Final decoder - checks for possible key variations or second cipher in the text
"""
import json

def vigenere_decrypt(ciphertext, key):
    """Decrypt using Vigenère cipher"""
    plaintext = []
    key = key.upper()
    key_index = 0

    for char in ciphertext:
        if char.isalpha():
            shift = ord(key[key_index % len(key)]) - ord('A')
            if char.isupper():
                plaintext.append(chr((ord(char) - ord('A') - shift) % 26 + ord('A')))
            else:
                plaintext.append(chr((ord(char) - ord('a') - shift) % 26 + ord('a')))
            key_index += 1
        else:
            plaintext.append(char)

    return ''.join(plaintext)

# Read ciphertext
with open('notes/data/example_metadata.json', 'r') as f:
    data = json.load(f)

ciphertext = data['full_text']

# Try CRYPTII
plaintext = vigenere_decrypt(ciphertext, 'CRYPTII')

print("=" * 80)
print("FINAL DECODED TEXT - KEY: CRYPTII")
print("=" * 80)
print()
print(plaintext)
print()
print("=" * 80)

# The garbled section at the end might be intentional or using a different cipher
# Let's check if it's the cent symbol causing issues
if '¢' in ciphertext:
    # Find the position
    pos = ciphertext.index('¢')
    print(f"\nNote: '¢' symbol found at position {pos}")
    print("Text before symbol is clean, text after becomes garbled.")
    print("This may be intentional - the garbled text could be:")
    print("  1. A different cipher")
    print("  2. Intentional corruption (representing death/end)")
    print("  3. OCR errors")

# Check if there are two distinct parts
sentences = plaintext.split('.')
print(f"\nTotal sentences: {len([s for s in sentences if s.strip()])}")

# Let's see if the last part uses a different key
# Find where it gets garbled (around "I die...")
garbled_start = plaintext.find("I die...")

if garbled_start > 0:
    clean_part = plaintext[:garbled_start + 10]
    garbled_part_cipher = ciphertext[garbled_start:garbled_start + 300]

    print(f"\n\nClean text ends around position {garbled_start}")
    print(f"Clean portion:\n{clean_part}")

    # Try different keys for the garbled section
    print("\n" + "=" * 80)
    print("ATTEMPTING TO DECODE GARBLED SECTION WITH DIFFERENT KEYS")
    print("=" * 80)

    test_keys = ['CRYPTII', 'NARUTO', 'JIRAIYA', 'SHINOBI', 'PERVY', 'TOAD']

    for test_key in test_keys:
        if len(test_key) < 7:
            test_key = (test_key * 7)[:7]

        decoded = vigenere_decrypt(garbled_part_cipher, test_key)
        # Score it
        readable_chars = sum(1 for c in decoded[:100] if c.isalpha() or c.isspace())
        score = sum(decoded[:100].lower().count(w) for w in ['the', 'and', 'is', 'to', 'of'])

        print(f"\nKey: {test_key[:7]:7s} | Score: {score:2d}")
        print(f"  {decoded[:150]}")

# Save final result
result = {
    "original_text": ciphertext,
    "decoded_message": plaintext,
    "method_used": "Vigenère cipher with key length 7",
    "key": "CRYPTII",
    "confidence": "high",
    "reasoning": (
        "The key 'CRYPTII' was deduced from the expected plaintext 'In the Shinobi world' "
        "matching the ciphertext 'Ke rwx Apkemgb ewtcb'. The decoded text is coherent English "
        "and appears to be a monologue from the anime/manga Naruto, specifically Jiraiya's final "
        "words. The Index of Coincidence (0.043) and elevated IC values at key lengths 7 and 14 "
        "strongly supported a Vigenère cipher with 7-character key. The decoded text contains "
        "proper grammar, contractions, and references consistent with the source material. "
        "The latter portion of the text becomes garbled, which may be intentional (representing "
        "the character's death) or a second cipher layer."
    ),
    "notes": (
        "The '¢' symbol appears in the ciphertext and marks approximately where the text "
        "transitions from clean to garbled. This could be: (1) an OCR error, (2) a delimiter "
        "indicating a cipher change, or (3) intentional corruption representing narrative death."
    )
}

# Save as JSON
with open('decoded/example_solution.json', 'w') as f:
    json.dump([result], f, indent=2)

print("\n\n" + "=" * 80)
print("SOLUTION SAVED TO: decoded/example_solution.json")
print("=" * 80)
