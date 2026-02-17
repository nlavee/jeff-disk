import sys
import re
import json
from collections import Counter

ENGLISH_FREQS = {
    'A': 0.08167, 'B': 0.01492, 'C': 0.02782, 'D': 0.04253, 'E': 0.12702,
    'F': 0.02228, 'G': 0.02015, 'H': 0.06094, 'I': 0.06966, 'J': 0.00153,
    'K': 0.00772, 'L': 0.04025, 'M': 0.02406, 'N': 0.06749, 'O': 0.07507,
    'P': 0.01929, 'Q': 0.00095, 'R': 0.05987, 'S': 0.06327, 'T': 0.09056,
    'U': 0.02758, 'V': 0.00978, 'W': 0.02360, 'X': 0.00150, 'Y': 0.01974,
    'Z': 0.00074
}

def chi_squared(text_counts, text_len):
    score = 0
    for char, freq in ENGLISH_FREQS.items():
        observed = text_counts.get(char, 0)
        expected = freq * text_len
        score += ((observed - expected) ** 2) / expected
    return score

def decrypt_caesar(text, shift):
    res = []
    for char in text:
        if 'A' <= char <= 'Z':
            res.append(chr((ord(char) - ord('A') - shift) % 26 + ord('A')))
        else:
            res.append(char)
    return "".join(res)

def solve_vigenere(text, key_len):
    key = ""
    # Split into columns
    columns = ['' for _ in range(key_len)]
    for i, char in enumerate(text):
        columns[i % key_len] += char
    
    for col in columns:
        best_shift = 0
        min_chi = float('inf')
        
        for shift in range(26):
            decrypted_col = decrypt_caesar(col, shift)
            counts = Counter(decrypted_col)
            chi = chi_squared(counts, len(col))
            if chi < min_chi:
                min_chi = chi
                best_shift = shift
        
        key += chr(best_shift + ord('A'))
        
    return key

def vigenere_decrypt(text, key):
    res = []
    key_idx = 0
    key = key.upper()
    for char in text:
        if 'A' <= char <= 'Z':
            shift = ord(key[key_idx % len(key)]) - ord('A')
            res.append(chr((ord(char) - ord('A') - shift) % 26 + ord('A')))
            key_idx += 1
        else:
            res.append(char)
    return "".join(res)

def vigenere_decrypt_keep_structure(full_text, key):
    res = []
    key_idx = 0
    key = key.upper()
    for char in full_text:
        if 'A' <= char.upper() <= 'Z':
            shift = ord(key[key_idx % len(key)]) - ord('A')
            base = ord('A') if char.isupper() else ord('a')
            res.append(chr((ord(char.upper()) - ord('A') - shift) % 26 + base))
            key_idx += 1
        else:
            res.append(char)
    return "".join(res)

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

    clean_text = re.sub(r'[^A-Za-z]', '', text).upper()
    
    print("Trying Key Length: 7")
    key7 = solve_vigenere(clean_text, 7)
    print(f"Found Key (Length 7): {key7}")
    decrypted7 = vigenere_decrypt_keep_structure(text, key7)
    # Corrected f-string usage
    print(f"Decryption Preview (7):\n{decrypted7[:200]}...")
    
    print("\nTrying Key Length: 14")
    key14 = solve_vigenere(clean_text, 14)
    print(f"Found Key (Length 14): {key14}")
    decrypted14 = vigenere_decrypt_keep_structure(text, key14)
    # Corrected f-string usage
    print(f"Decryption Preview (14):\n{decrypted14[:200]}...")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        main(sys.argv[1])
    else:
        print("Usage: python solve_vigenere.py <filepath>")
