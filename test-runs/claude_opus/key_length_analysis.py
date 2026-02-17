#!/usr/bin/env python3
"""
Deeper analysis of key length using multiple methods
"""

from collections import Counter
import re

def read_ciphertext(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        return f.read()

def extract_alpha_only(text):
    return ''.join(c for c in text if c.isalpha())

def friedman_test(text):
    """
    Use Friedman test to estimate key length
    Based on the formula: kappa_p ≈ (kappa_o - kappa_r) / (kappa_p - kappa_r)
    where kappa_o is observed IoC
    """
    text = text.upper()
    n = len(text)

    # Calculate observed IoC
    freq = Counter(text)
    ioc_obs = sum(count * (count - 1) for count in freq.values()) / (n * (n - 1))

    # English IoC ≈ 0.067, Random IoC ≈ 0.038
    ioc_english = 0.067
    ioc_random = 0.038

    # Estimate key length
    if abs(ioc_obs - ioc_random) < 0.001:
        return None

    key_length = (ioc_english - ioc_random) / (ioc_obs - ioc_random)

    return key_length, ioc_obs

def test_key_length(text, key_length):
    """
    Test a specific key length by calculating average IoC of subsequences
    For correct key length, subsequences should have IoC close to English (0.067)
    """
    text = text.upper()

    subsequences = ['' for _ in range(key_length)]

    for i, char in enumerate(text):
        subsequences[i % key_length] += char

    iocs = []
    for subseq in subsequences:
        if len(subseq) > 1:
            n = len(subseq)
            freq = Counter(subseq)
            ioc = sum(count * (count - 1) for count in freq.values()) / (n * (n - 1))
            iocs.append(ioc)

    avg_ioc = sum(iocs) / len(iocs) if iocs else 0
    return avg_ioc, iocs

def analyze_specific_repeats(text):
    """Analyze specific interesting repeats"""
    print("=== ANALYSIS OF KEY REPEATS ===\n")

    # Find "btlbzwtrxhv" positions
    pattern = "btlbzwtrxhv"
    positions = []
    for i in range(len(text) - len(pattern) + 1):
        if text[i:i+len(pattern)].lower() == pattern:
            positions.append(i)

    if len(positions) >= 2:
        print(f"The 11-character sequence '{pattern}' repeats:")
        print(f"  Position 1: {positions[0]}")
        print(f"  Position 2: {positions[1]}")
        print(f"  Distance: {positions[1] - positions[0]}")
        print(f"  This distance suggests key length divides 91")
        print(f"  Factors of 91: {[i for i in range(1, 92) if 91 % i == 0]}")
        print()

    # Find "tbbpgi" repeats
    pattern2 = "tbbpgi"
    positions2 = []
    for i in range(len(text) - len(pattern2) + 1):
        if text[i:i+len(pattern2)].lower() == pattern2:
            positions2.append(i)

    if len(positions2) >= 2:
        print(f"The 6-character sequence '{pattern2}' appears at:")
        for pos in positions2:
            print(f"  Position: {pos}")
        if len(positions2) >= 2:
            distances = [positions2[i+1] - positions2[i] for i in range(len(positions2)-1)]
            print(f"  Distances: {distances}")
        print()

def main():
    ciphertext = read_ciphertext('ciphertext.txt')
    alpha_text = extract_alpha_only(ciphertext)

    print("DETAILED KEY LENGTH ANALYSIS")
    print("=" * 80)
    print()

    # Friedman test
    result = friedman_test(alpha_text)
    if result:
        key_length_est, ioc_obs = result
        print(f"Friedman Test Estimate:")
        print(f"  Observed IoC: {ioc_obs:.4f}")
        print(f"  Estimated key length: {key_length_est:.2f}")
        print()

    # Specific repeat analysis
    analyze_specific_repeats(alpha_text)

    # Test candidate key lengths
    print("=== TESTING CANDIDATE KEY LENGTHS ===\n")
    print("For correct key length, average IoC of subsequences should be ~0.067\n")

    candidates = [2, 3, 4, 5, 6, 7, 11, 13, 14, 21, 26, 91]

    results = []
    for klen in candidates:
        avg_ioc, individual_iocs = test_key_length(alpha_text, klen)
        results.append((klen, avg_ioc))
        print(f"Key length {klen:2d}: Average IoC = {avg_ioc:.4f}")

    # Find best match
    print("\n" + "=" * 80)
    print("\nKey lengths sorted by IoC (closest to 0.067 is best):\n")

    results.sort(key=lambda x: abs(x[1] - 0.067))
    for klen, avg_ioc in results[:10]:
        diff = abs(avg_ioc - 0.067)
        stars = "***" if diff < 0.005 else "**" if diff < 0.010 else "*" if diff < 0.015 else ""
        print(f"  Key length {klen:2d}: IoC = {avg_ioc:.4f} (diff: {diff:.4f}) {stars}")

    print("\n" + "=" * 80)
    print("\nADDITIONAL OBSERVATIONS:")
    print()
    print("1. The 11-character repeat 'btlbzwtrxhv' at distance 91 is CRITICAL")
    print("   - 91 = 7 × 13")
    print("   - Key length must be a divisor of 91: {1, 7, 13, 91}")
    print()
    print("2. Factor analysis showed:")
    print("   - Factor 7: appears in 42 distances (very strong)")
    print("   - Factor 13: appears in 25 distances (strong)")
    print("   - Factor 2: appears in 46 distances (but 2 doesn't divide 91)")
    print()
    print("3. Given the long exact repeat (11 chars), key length 7 or 13 most likely")
    print("   - Key length 91 is impractically long")
    print("   - Key length 1 would be Caesar cipher (not polyalphabetic)")

if __name__ == "__main__":
    main()
