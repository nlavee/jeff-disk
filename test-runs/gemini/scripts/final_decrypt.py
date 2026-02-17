import json
import sys

def vigenere_decrypt(text, key, start_index=0):
    res = []
    key_idx = start_index
    key = key.upper()
    for char in text:
        if 'A' <= char.upper() <= 'Z':
            shift = ord(key[key_idx % len(key)]) - ord('A')
            base = ord('A') if char.isupper() else ord('a')
            
            # Decrypt: (Cipher - Shift) % 26
            decrypted_char = chr((ord(char.upper()) - ord('A') - shift) % 26 + base)
            res.append(decrypted_char)
            key_idx += 1
        else:
            res.append(char)
    return "".join(res), key_idx

def main():
    try:
        with open('notes/data/example_1_metadata.json', 'r') as f:
            data = json.load(f)
            full_text = data['full_text']
    except Exception as e:
        print(f"Error reading file: {e}")
        return

    key = "CRYPTII"
    
    # Split by the separator
    if '¢' in full_text:
        parts = full_text.split('¢')
        part1 = parts[0]
        part2 = parts[1]
    else:
        part1 = full_text
        part2 = ""

    print(f"--- Decrypting Part 1 with key '{key}' ---")
    decrypted_part1, key_idx_after_part1 = vigenere_decrypt(part1, key)
    print(decrypted_part1)
    
    if part2:
        print(f"\n--- Decrypting Part 2 ---")
        
        # We found that offset +1 works best
        offset = 1
        current_idx = key_idx_after_part1 + offset
        decrypted_part2, _ = vigenere_decrypt(part2, key, start_index=current_idx)
        
        print(decrypted_part2)
        
        full_decrypted = decrypted_part1 + "¢" + decrypted_part2
        
        # Save to a file for easy reading by the tool
        with open('decoded/temp_full_output.txt', 'w') as out:
            out.write(full_decrypted)

if __name__ == "__main__":
    main()
