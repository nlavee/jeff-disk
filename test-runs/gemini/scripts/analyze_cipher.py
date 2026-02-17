import sys
import re
import json
from collections import Counter

def calculate_ioc(text):
    if not text:
        return 0
    counts = Counter(text)
    numerator = sum(n * (n - 1) for n in counts.values())
    n = len(text)
    denominator = n * (n - 1)
    return numerator / denominator if denominator > 0 else 0

def kasiski_examination(text):
    # Find repeated sequences of length 3 to 5
    sequences = {}
    for length in range(3, 6):
        for i in range(len(text) - length):
            seq = text[i:i+length]
            if seq not in sequences:
                sequences[seq] = []
            sequences[seq].append(i)
    
    distances = []
    for seq, positions in sequences.items():
        if len(positions) > 1:
            for i in range(len(positions) - 1):
                distances.append(positions[i+1] - positions[i])
                
    return distances

def get_factors(n):
    factors = set()
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            factors.add(i)
            factors.add(n // i)
    return factors

def main(filepath):
    try:
        with open(filepath, 'r') as f:
            content = f.read()
            try:
                data = json.loads(content)
                text = data.get('full_text', '')
            except json.JSONDecodeError:
                text = content
    except Exception as e:
        print(f"Error reading file: {e}")
        return

    # Clean text: keep only letters, uppercase
    clean_text = re.sub(r'[^A-Za-z]', '', text).upper()
    
    if not clean_text:
        print("No text found to analyze.")
        return

    print(f"Text Length: {len(clean_text)}")
    print(f"Overall IoC: {calculate_ioc(clean_text):.4f}")
    
    print("\n--- Kasiski Examination ---")
    distances = kasiski_examination(clean_text)
    factor_counts = Counter()
    for d in distances:
        factors = get_factors(d)
        for factor in factors:
            if factor <= 20: # Focus on reasonable key lengths
                factor_counts[factor] += 1
    
    print("Most common factors (likely key lengths):")
    for factor, count in factor_counts.most_common(5):
        print(f"Length {factor}: {count} occurrences")
        
    print("\n--- Friedman Test (IoC per period) ---")
    # Check periods 1 to 20
    best_period = 0
    best_ioc = 0
    for period in range(1, 21):
        slices = ['' for _ in range(period)]
        for i, char in enumerate(clean_text):
            slices[i % period] += char
        
        avg_ioc = 0
        if period > 0:
            avg_ioc = sum(calculate_ioc(s) for s in slices) / period
            
        print(f"Period {period}: Avg IoC = {avg_ioc:.4f}")
        if avg_ioc > best_ioc and period > 1: # exclude period 1 as it's the base IoC
             best_ioc = avg_ioc
             best_period = period

if __name__ == "__main__":
    if len(sys.argv) > 1:
        main(sys.argv[1])
    else:
        print("Usage: python analyze_cipher.py <filepath>")
