#!/usr/bin/env python3
"""
Cryptanalysis script for determining cipher type and key length
"""

import re
from collections import Counter, defaultdict
from math import gcd
from functools import reduce

def read_ciphertext(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        return f.read()

def extract_alpha_only(text):
    """Extract only alphabetic characters"""
    return ''.join(c for c in text if c.isalpha())

def find_repeated_sequences(text, min_length=3, max_length=15):
    """Find all repeated sequences and their positions"""
    repeats = defaultdict(list)

    for length in range(min_length, max_length + 1):
        for i in range(len(text) - length + 1):
            seq = text[i:i+length]
            repeats[seq].append(i)

    # Filter to only those that repeat
    return {seq: positions for seq, positions in repeats.items() if len(positions) > 1}

def calculate_distances(positions):
    """Calculate all pairwise distances between positions"""
    distances = []
    for i in range(len(positions)):
        for j in range(i + 1, len(positions)):
            distances.append(positions[j] - positions[i])
    return distances

def gcd_list(numbers):
    """Calculate GCD of a list of numbers"""
    if not numbers:
        return 0
    return reduce(gcd, numbers)

def factor_distances(distances):
    """Find common factors in distances"""
    if not distances:
        return {}

    # Count factors
    factor_counts = Counter()
    for d in distances:
        for i in range(2, min(d + 1, 30)):  # Check factors up to 30
            if d % i == 0:
                factor_counts[i] += 1

    return factor_counts

def kasiski_examination(text):
    """Perform Kasiski examination to estimate key length"""
    print("=== KASISKI EXAMINATION ===\n")

    # Find repeated sequences
    repeats = find_repeated_sequences(text, min_length=3, max_length=15)

    # Sort by frequency and length
    sorted_repeats = sorted(repeats.items(),
                           key=lambda x: (len(x[1]), len(x[0])),
                           reverse=True)

    all_distances = []

    print(f"Top repeated sequences (showing first 30):\n")
    for seq, positions in sorted_repeats[:30]:
        distances = calculate_distances(positions)
        all_distances.extend(distances)

        print(f"'{seq}' (length {len(seq)}): appears {len(positions)} times")
        print(f"  Positions: {positions[:10]}{'...' if len(positions) > 10 else ''}")
        print(f"  Distances: {distances}")
        if distances:
            print(f"  GCD of distances: {gcd_list(distances)}")
        print()

    # Analyze all distances
    print("\n=== DISTANCE FACTOR ANALYSIS ===\n")
    if all_distances:
        factor_counts = factor_distances(all_distances)
        print("Most common factors in repeat distances:")
        for factor, count in sorted(factor_counts.items(), key=lambda x: x[1], reverse=True)[:20]:
            print(f"  Factor {factor}: appears in {count} distances")

        overall_gcd = gcd_list(all_distances)
        print(f"\nGCD of all distances: {overall_gcd}")

        return factor_counts, overall_gcd

    return {}, 0

def analyze_single_letter_words(text):
    """Analyze single-letter words"""
    print("\n=== SINGLE-LETTER WORD ANALYSIS ===\n")

    # Extract words
    words = re.findall(r'\b\w+\b', text)
    single_letters = [w for w in words if len(w) == 1]

    print(f"Total single-letter words: {len(single_letters)}")
    print(f"Unique single-letter words: {Counter(single_letters)}")
    print(f"\nIn monoalphabetic cipher, we'd expect only ~2 unique single-letter words (I, a)")
    print(f"Found {len(set(single_letters))} unique single-letter words: {set(single_letters)}")

    return single_letters

def analyze_contractions(text):
    """Analyze apostrophe contractions"""
    print("\n=== CONTRACTION ANALYSIS ===\n")

    contractions = re.findall(r"\b\w+'\w+\b", text)
    print(f"Found {len(contractions)} contractions:")

    contraction_counts = Counter(contractions)
    for contr, count in contraction_counts.most_common():
        print(f"  {contr}: {count} times")

    # Look for patterns like X'm (I'm)
    two_letter_contractions = [c for c in contractions if len(c) == 3 and c[2] == 'e']
    if two_letter_contractions:
        print(f"\nPotential \"I'm\" patterns (X'me or X'm):")
        for contr in two_letter_contractions:
            print(f"  {contr}")

def analyze_sentence_initial_words(text):
    """Analyze words that appear at sentence beginnings"""
    print("\n=== SENTENCE-INITIAL WORD ANALYSIS ===\n")

    # Split by sentence-ending punctuation
    sentences = re.split(r'[.!?]+', text)

    initial_words = []
    for sent in sentences:
        words = re.findall(r'\b\w+\b', sent.strip())
        if words:
            initial_words.append(words[0])

    print("Sentence-initial words:")
    word_counts = Counter(initial_words)
    for word, count in word_counts.most_common(15):
        print(f"  {word}: {count} times")

    # Check for "Jwk"
    if 'Jwk' in word_counts:
        print(f"\n'Jwk' appears {word_counts['Jwk']} times as sentence-initial word")
        print("This could be 'But', 'The', or another common sentence starter")

def calculate_ioc_letters_only(text):
    """Calculate IoC using only letters (no spaces/punctuation)"""
    alpha_text = extract_alpha_only(text).upper()
    n = len(alpha_text)

    if n <= 1:
        return 0

    freq = Counter(alpha_text)
    ioc = sum(count * (count - 1) for count in freq.values()) / (n * (n - 1))

    return ioc

def main():
    ciphertext = read_ciphertext('ciphertext.txt')

    print("CRYPTANALYSIS REPORT")
    print("=" * 80)
    print()

    # Basic stats
    alpha_only = extract_alpha_only(ciphertext).upper()
    print(f"Total characters (including spaces/punct): {len(ciphertext)}")
    print(f"Alphabetic characters only: {len(alpha_only)}")

    # Recalculate IoC with letters only
    ioc_letters = calculate_ioc_letters_only(ciphertext)
    print(f"\nIoC (letters only): {ioc_letters:.4f}")
    print(f"  English text: ~0.067")
    print(f"  Random text: ~0.038")
    print(f"  Vigenère cipher: typically 0.041-0.048")

    print("\n" + "=" * 80 + "\n")

    # Kasiski examination
    alpha_text = extract_alpha_only(ciphertext)
    factor_counts, overall_gcd = kasiski_examination(alpha_text)

    # Single-letter words
    analyze_single_letter_words(ciphertext)

    # Contractions
    analyze_contractions(ciphertext)

    # Sentence-initial words
    analyze_sentence_initial_words(ciphertext)

    # Final assessment
    print("\n" + "=" * 80)
    print("\n=== CIPHER TYPE ASSESSMENT ===\n")

    print("EVIDENCE FOR POLYALPHABETIC CIPHER (Vigenère):")
    print("✓ IoC = 0.043 (between English 0.067 and random 0.038)")
    print(f"✓ {len(set([w for w in re.findall(r'\\b\\w+\\b', ciphertext) if len(w) == 1]))} unique single-letter words (expect 2 for monoalphabetic)")
    print("✓ Structure preserved (spaces, punctuation, capitalization)")
    print("✓ Multiple contractions with different first letters (K'me, Z'b)")

    if factor_counts:
        top_factors = sorted(factor_counts.items(), key=lambda x: x[1], reverse=True)[:5]
        print(f"\nMost likely key lengths based on Kasiski examination:")
        for factor, count in top_factors:
            print(f"  Length {factor}: supported by {count} repeated sequence distances")

if __name__ == "__main__":
    main()
