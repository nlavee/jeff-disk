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

    # Check alpha count of Part 1
    parts = text.split('¢')
    p1_alpha = re.sub(r'[^A-Za-z]', '', parts[0])
    print(f"Part 1 Alpha Count: {len(p1_alpha)}")
    print(f"Remainder modulo 7: {len(p1_alpha) % 7}")
    
    key = "CRYPTII"
    decrypted_full = vigenere_decrypt_keep_structure(text, key)
    print("\n--- Full Decrypted Text ---")
    print(decrypted_full)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        main(sys.argv[1])
    else:
        print("Usage: python solve_full.py <filepath>")
