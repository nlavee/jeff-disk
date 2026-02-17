#!/usr/bin/env python3
"""
Statistical analysis script to help identify cipher type
"""
import json
import math
from collections import Counter

# Read metadata
with open('notes/data/example_metadata.json', 'r') as f:
    data = json.load(f)

text = data['full_text']
# Remove non-alpha for some calculations
alpha_only = ''.join(c for c in text if c.isalpha())

print("=== STATISTICAL ANALYSIS ===\n")

# 1. Calculate Kappa Index of Coincidence for different key lengths
print("1. KAPPA IC TEST (for Vigenère key length detection):")
def calculate_ic(text):
    n = len(text)
    if n <= 1:
        return 0
    freq = Counter(text.lower())
    ic = sum(f * (f - 1) for f in freq.values()) / (n * (n - 1))
    return ic

# Test key lengths 1-20
for key_len in range(1, 21):
    ics = []
    for start in range(key_len):
        subseq = alpha_only[start::key_len]
        if len(subseq) > 1:
            ics.append(calculate_ic(subseq))
    avg_ic = sum(ics) / len(ics) if ics else 0
    if avg_ic > 0.06:  # Close to English
        print(f"  Key length {key_len}: Avg IC = {avg_ic:.4f} ***LIKELY***")
    else:
        print(f"  Key length {key_len}: Avg IC = {avg_ic:.4f}")

print("\n2. FRIEDMAN TEST (Expected key length):")
ic_observed = 0.043
ic_english = 0.067
ic_random = 0.038
n = len(alpha_only)
key_length_estimate = (ic_english - ic_random) / (ic_observed - ic_random)
print(f"  Estimated key length: {key_length_estimate:.2f}")

print("\n3. CHI-SQUARED TEST (vs English frequencies):")
english_freq = {
    'e': 12.70, 't': 9.06, 'a': 8.17, 'o': 7.51, 'i': 6.97,
    'n': 6.75, 's': 6.33, 'h': 6.09, 'r': 5.99, 'd': 4.25,
    'l': 4.03, 'c': 2.78, 'u': 2.76, 'm': 2.41, 'w': 2.36,
    'f': 2.23, 'g': 2.02, 'y': 1.97, 'p': 1.93, 'b': 1.29,
    'v': 0.98, 'k': 0.77, 'j': 0.15, 'x': 0.15, 'q': 0.10, 'z': 0.07
}

# Calculate observed frequencies
obs_freq = Counter(alpha_only.lower())
total = sum(obs_freq.values())
obs_percentages = {char: (count/total)*100 for char, count in obs_freq.items()}

# Try all 26 Caesar shifts
print("  Testing Caesar shifts:")
min_chi = float('inf')
best_shift = 0
for shift in range(26):
    chi_squared = 0
    for char in 'abcdefghijklmnopqrstuvwxyz':
        shifted_char = chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
        expected = english_freq.get(char, 0)
        observed = obs_percentages.get(shifted_char, 0)
        if expected > 0:
            chi_squared += ((observed - expected) ** 2) / expected
    if chi_squared < min_chi:
        min_chi = chi_squared
        best_shift = shift
    if chi_squared < 50:  # Threshold for "good" match
        print(f"    Shift {shift}: χ² = {chi_squared:.2f} ***POTENTIAL MATCH***")

print(f"\n  Best shift: {best_shift} (χ² = {min_chi:.2f})")

print("\n4. PATTERN ANALYSIS:")
print(f"  Repeated patterns (trigrams): {data['metrics']['top_trigrams']}")
print(f"  'MPM' appears {data['metrics']['top_trigrams']['MPM']} times - may indicate common word like 'THE' or 'AND'")

print("\n5. WORD STRUCTURE:")
words = text.split()
short_words = [w for w in words if len(w) <= 3 and w.isalpha()]
print(f"  1-3 letter words (first 20): {short_words[:20]}")
print(f"  These may be 'I', 'a', 'to', 'the', 'and', 'is', 'it', etc.")

print("\n6. CAPITALIZATION PATTERNS:")
caps = [c for c in text if c.isupper()]
print(f"  Capital letters: {caps}")
print(f"  Count: {len(caps)} - likely preserved from plaintext")

print("\n=== CONCLUSION ===")
print("Based on IC and distribution, likely ciphers (in order):")
print("  1. Vigenère cipher (polyalphabetic substitution)")
print("  2. Running key cipher")
print("  3. Autokey cipher")
print("  4. Beaufort cipher variant")
