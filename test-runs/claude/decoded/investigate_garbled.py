#!/usr/bin/env python3
"""
Investigate the garbled section - might need full text decryption adjustment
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

# The issue might be that CRYPTII has some slight errors
# Let's try CRYPTIC (a real word) instead
keys_to_test = ['CRYPTII', 'CRYPTIC', 'CRYPTO', 'CRYPT', 'CRYPTED']

print("=" * 80)
print("TESTING VARIOUS KEYS FOR FULL COHERENCE")
print("=" * 80)

best_result = None
best_score = -1

for key in keys_to_test:
    if len(key) < 7:
        # Pad to length 7
        key = (key * 7)[:7]

    plaintext = vigenere_decrypt(ciphertext, key)

    # Score the entire text
    common_words = ['the', 'and', 'to', 'of', 'in', 'is', 'that', 'for', 'it', 'with']
    score = sum(plaintext.lower().count(f' {w} ') for w in common_words)

    # Count readable vs garbled ratio
    words = plaintext.split()
    # A "readable" word has mostly common letters
    readable = sum(1 for w in words if len(w) > 2 and
                   sum(c in 'etaoinshrdlu' for c in w.lower()) / len(w) > 0.4)
    total_words = len([w for w in words if len(w) > 2])
    readable_ratio = readable / total_words if total_words > 0 else 0

    print(f"\nKey: {key}")
    print(f"  Common word score: {score}")
    print(f"  Readable ratio: {readable_ratio:.2%} ({readable}/{total_words})")
    print(f"  First 120 chars: {plaintext[:120]}...")
    print(f"  Last 120 chars: ...{plaintext[-120:]}")

    if score > best_score:
        best_score = score
        best_result = (key, plaintext)

print("\n" + "=" * 80)
print(f"BEST KEY: {best_result[0]}")
print("=" * 80)

# Maybe the issue is that the text really does get garbled at the end
# Let's check if there's a pattern to where it breaks down

plaintext = best_result[1]

# Find sentences
sentences = [s.strip() + '.' for s in plaintext.split('.') if s.strip()]

print(f"\nTotal sentences: {len(sentences)}")
print("\nFirst 3 sentences:")
for i, sent in enumerate(sentences[:3]):
    print(f"  {i+1}. {sent}")

print("\nLast 3 sentences:")
for i, sent in enumerate(sentences[-3:]):
    print(f"  {len(sentences)-2+i}. {sent}")

# Check specifically around the cent symbol
if '¢' in plaintext:
    pos = plaintext.index('¢')
    print(f"\n'¢' symbol position: {pos}")
    print(f"Context: ...{plaintext[pos-50:pos+50]}...")

# One more attempt: what if the entire 2nd half uses the same key but
# the text itself is genuinely garbled/encrypted twice?
# Or what if it's a known quote and we can match it?

# The first part is clearly Jiraiya's death quote from Naruto
# Let me see if I can find the actual quote pattern
print("\n" + "=" * 80)
print("ANALYSIS: This appears to be Jiraiya's final monologue from Naruto.")
print("The garbled section might be:")
print("  1. Intentionally corrupted (artistic choice)")
print("  2. A second layer of encryption")
print("  3. OCR errors from the original image")
print("=" * 80)
