#!/usr/bin/env python3
"""
Refined Vigenère decoder with better key search and manual adjustments
"""
import json
import string
from collections import Counter

ENGLISH_FREQ = {
    'a': 8.17, 'b': 1.29, 'c': 2.78, 'd': 4.25, 'e': 12.70, 'f': 2.23,
    'g': 2.02, 'h': 6.09, 'i': 6.97, 'j': 0.15, 'k': 0.77, 'l': 4.03,
    'm': 2.41, 'n': 6.75, 'o': 7.51, 'p': 1.93, 'q': 0.10, 'r': 5.99,
    's': 6.33, 't': 9.06, 'u': 2.76, 'v': 0.98, 'w': 2.36, 'x': 0.15,
    'y': 1.97, 'z': 0.07
}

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

def score_english(text):
    """Score how English-like the text is"""
    text = text.lower()
    common_bigrams = ['th', 'he', 'in', 'er', 'an', 're', 'on', 'at', 'en', 'nd']
    common_trigrams = ['the', 'and', 'ing', 'her', 'hat', 'his', 'tha', 'ere', 'for', 'ent']

    bigram_score = sum(text.count(bg) for bg in common_bigrams)
    trigram_score = sum(text.count(tg) for tg in common_trigrams) * 2

    # Penalize uncommon letters
    rare_letters = text.count('q') + text.count('z') + text.count('x') + text.count('j')

    return bigram_score + trigram_score - rare_letters

# Read ciphertext
with open('notes/data/example_metadata.json', 'r') as f:
    data = json.load(f)

ciphertext = data['full_text']

print("=" * 80)
print("REFINED VIGENÈRE KEY SEARCH")
print("=" * 80)

# Based on "In tde Shinoni" -> "In the Shinobi", let's check what key produces this
# K -> I means shift of 2 (K=10, I=8, diff=2, so key char = C)
# e -> n means shift of 17 (e=4, n=13, diff=-9 = 17, so key char = R)
# Let's analyze the pattern more carefully

# Try variations around CRYTTII
key_candidates = [
    'CRYTTII',
    'CRYPTIC',
    'CRYPTII',
    'CRYPTTI',
    'CRYTTIC',
]

# Also try common 7-letter words
key_candidates.extend([
    'KEYWORD',
    'FREEDOM',
    'SHINOBI',
    'NARUTO',  # Guessing based on "Shinobi" reference
    'JUTSU',
    'VILLAGE',
])

# Try to deduce key from known plaintext
# "In the Shinobi world" should be the start
expected_start = "In the Shinobi world"
cipher_start = "Ke rwx Apkemgb ewtcb"

# Extract key from first few words
deduced_key = []
cipher_alpha = ''.join(c for c in cipher_start if c.isalpha())
expected_alpha = ''.join(c for c in expected_start if c.isalpha())

print("\nDeducing key from expected start: 'In the Shinobi world'")
print(f"Ciphertext start: '{cipher_start}'")
print()

for i in range(min(len(cipher_alpha), len(expected_alpha))):
    c_char = cipher_alpha[i].upper()
    p_char = expected_alpha[i].upper()

    # Key = (C - P) mod 26
    shift = (ord(c_char) - ord(p_char)) % 26
    key_char = chr(shift + ord('A'))
    deduced_key.append(key_char)

    if len(deduced_key) == 7:
        break

if len(deduced_key) >= 7:
    deduced_key_str = ''.join(deduced_key[:7])
    print(f"Deduced key from first 7 letters: {deduced_key_str}")
    key_candidates.insert(0, deduced_key_str)
else:
    print(f"Partial deduction: {''.join(deduced_key)}")

print("\n" + "=" * 80)
print("TESTING KEY CANDIDATES")
print("=" * 80 + "\n")

results = []

for key in key_candidates:
    if len(key) != 7:
        continue

    plaintext = vigenere_decrypt(ciphertext, key)
    score = score_english(plaintext)

    # Count common words
    common_words = ['the', 'and', 'for', 'are', 'but', 'not', 'you', 'all',
                   'was', 'have', 'had', 'his', 'her', 'with', 'that', 'this']
    word_count = sum(plaintext.lower().count(f' {word} ') for word in common_words)

    results.append({
        'key': key,
        'score': score,
        'common_words': word_count,
        'plaintext': plaintext,
        'preview': plaintext[:200]
    })

    print(f"Key: {key} | Score: {score:4d} | Common words: {word_count:2d}")
    print(f"  Preview: {plaintext[:120]}...")
    print()

# Sort by score
results.sort(key=lambda x: x['score'], reverse=True)

print("=" * 80)
print(f"BEST KEY: {results[0]['key']} (Score: {results[0]['score']})")
print("=" * 80)
print("\nFULL DECRYPTED TEXT:")
print("-" * 80)
print(results[0]['plaintext'])
print("-" * 80)

# Save the best result
with open('decoded/refined_results.json', 'w') as f:
    json.dump({
        'best_key': results[0]['key'],
        'plaintext': results[0]['plaintext'],
        'score': results[0]['score'],
        'all_results': [{'key': r['key'], 'score': r['score'], 'preview': r['preview']}
                       for r in results[:5]]
    }, f, indent=2)

print("\nResults saved to decoded/refined_results.json")
