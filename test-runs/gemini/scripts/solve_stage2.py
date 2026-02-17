import sys
import re
import json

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

    key = "CRYPTII"
    decrypted_full = vigenere_decrypt_keep_structure(text, key)
    
    parts = decrypted_full.split('¢')
    
    print("--- Part 1 Decrypted (with typos) ---")
    print(parts[0])
    
    if len(parts) > 1:
        print("\n--- Part 2 (Raw Decrypted with CRYPTII - Likely Garbage) ---")
        print(parts[1])
        
        # We need the original ciphertext for Part 2 to try a NEW key
        original_parts = text.split('¢')
        if len(original_parts) > 1:
            print("\n--- Part 2 (Original Ciphertext) ---")
            print(original_parts[1])

if __name__ == "__main__":
    if len(sys.argv) > 1:
        main(sys.argv[1])
    else:
        print("Usage: python solve_stage2.py <filepath>")
