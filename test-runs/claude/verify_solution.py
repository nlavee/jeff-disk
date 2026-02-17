#!/usr/bin/env python3
"""
Verification script for Vigenère cipher decryption.
Verifies that the key 'CRYPTII' correctly decodes the ciphertext.
"""

def vigenere_decrypt(ciphertext, key):
    """
    Decrypt Vigenère cipher using the given key.

    Args:
        ciphertext: The encrypted text
        key: The decryption key (7 characters)

    Returns:
        Decrypted plaintext
    """
    key = key.upper()
    keylen = len(key)
    plaintext = []
    alpha_index = 0  # Track position in alphabet-only sequence

    for char in ciphertext:
        if char.isalpha():
            # Determine if uppercase or lowercase
            base = ord('A') if char.isupper() else ord('a')

            # Get the key character for this position
            key_char = key[alpha_index % keylen]
            shift = ord(key_char) - ord('A')

            # Decrypt: P = (C - K) mod 26
            decrypted = chr((ord(char) - base - shift) % 26 + base)
            plaintext.append(decrypted)

            alpha_index += 1
        else:
            # Preserve non-alphabetic characters
            plaintext.append(char)

    return ''.join(plaintext)


def main():
    # Load the ciphertext
    ciphertext = """Ke rwx Apkemgb ewtcb... xm'a vqk fdp gww cgkx. Qb'u yml
rwe fzc... Haqvgsg'h eqng zq chb ugrajkml dp fdp bpgp
jxom. Jwk ppmpmt zr'h fmiulptw jg yyyi mpma dyctom vf
yrvwuregha, jmhfpt mpmki bttbp. Op jxym pcj ptttta sctg
nene mu gwbjzlv ucb hrganzm. eflibvecejn kmrgtrtw jg
Vjsctlm. Weygem bq jrdi ug higtgl, ipu sctjtg km ekwbgtr
tbbpgi kn Lbcfvli hz ua decmwz. Efketzmf km iam otvyi
tvl evjtuzivvb sxmlu fd iam Pqbyvx. Ug ctrxhva cic
ikqnnzlv bvakxlxyqkcer iaqvij gewmmf, Z uxlp bjrr x
vwenu fpom Lkvb absm graw hn bjv Fddiog. R rpem qu flar
ia ifms ta qvj dxgit vlpe hn mxvlil. I xnfr ipgav... rls
fgavritl izg rl xfxwtkyem xitk mu mpm remi maw. K'me
abdmf dw abnm ccupra jgcgtoqvi kfpm bpg cchlwvu Z
jttzvgu ygx epck fdgml ov... G hpwzg Z'b pvkwogjxlp i
fvcs lw Otvyi. Mpiv zr Lhctf fzabbmtrrt ttt op dpbtctvq.
X wqm... ¢ jnaxviku Qwbvwdz . Yi emiuk rwtb'a jfu xm eiu
jseiwagu rd zw. Jwk rwba... ua gjdm bekjr. Br bike
cewqvi cgzx bpkj, rwx ozgrr ahzl gebtk xzqgftlqmf. Kfpm
Q eqljs um bjv mcx bw ilgsx i zgmmanbqge. Y exzaqe uwh
eqne kpdm i iicpm kpqzat mpiv ngae jzkee tbbpgi nttkm qi
btlbzwtrxhv bq kft pwznu mu mpm Uygchjq. K kfdnopy Z
udntl fvdttb Xezl, hmwx vyc Pdibulix, tvl urtt mpm yfpaw
nzqd btlbzwtrxhv. Jwk ge mpm geb... X yign kfpm bwq. Yml
igbkwsa... awe urb iaib vygh pqtn sc... iam mpugez bekjr
ih bpg kyax wn Lzppbgi vyc Vtttcer. Laib c nmgmptgjq
hmwza zr inzvgu mjm bw dv

"""

    key = "CRYPTII"

    print("=" * 70)
    print("VIGENÈRE CIPHER DECRYPTION VERIFICATION")
    print("=" * 70)
    print(f"\nKey: {key}")
    print(f"Key Length: {len(key)}")
    print(f"Ciphertext Length: {len(ciphertext)} characters")
    print(f"Alphabetic Characters: {sum(1 for c in ciphertext if c.isalpha())}")
    print("\n" + "=" * 70)
    print("DECRYPTION RESULT")
    print("=" * 70)

    # Decrypt
    plaintext = vigenere_decrypt(ciphertext, key)

    print("\nFull Decrypted Text:")
    print("-" * 70)
    print(plaintext)
    print("-" * 70)

    # Extract clean portion (first 820 characters)
    clean_portion = plaintext[:820]

    print("\n" + "=" * 70)
    print("CLEAN PORTION (First 820 Characters)")
    print("=" * 70)
    print(clean_portion)
    print("-" * 70)

    # Statistical validation
    words = plaintext.split()
    common_words = ['the', 'and', 'to', 'of', 'a', 'in', 'is', 'it', 'you', 'that',
                   'he', 'was', 'for', 'on', 'are', 'as', 'with', 'his', 'they', 'I',
                   'at', 'be', 'this', 'have', 'from', 'or', 'had', 'by', 'not', 'my']

    common_count = sum(1 for word in words if word.lower().strip('.,!?;:') in common_words)

    print("\n" + "=" * 70)
    print("STATISTICAL VALIDATION")
    print("=" * 70)
    print(f"Total Words: {len(words)}")
    print(f"Common English Words Found: {common_count}")
    print(f"Common Word Ratio: {common_count / len(words) * 100:.2f}%")

    # Check for contractions
    contractions = ["it's", "I've", "I'd", "you're", "we're", "they're", "wasn't", "isn't"]
    found_contractions = [c for c in contractions if c in plaintext.lower()]
    print(f"Contractions Found: {len(found_contractions)} ({', '.join(found_contractions)})")

    # Validation
    print("\n" + "=" * 70)
    print("VALIDATION SUMMARY")
    print("=" * 70)

    validation_passed = True

    # Check 1: Common words present
    if common_count >= 20:
        print("✅ PASS: Common English words detected (>=20)")
    else:
        print(f"❌ FAIL: Insufficient common words ({common_count} < 20)")
        validation_passed = False

    # Check 2: Contractions present
    if len(found_contractions) >= 2:
        print("✅ PASS: Contractions detected")
    else:
        print("❌ FAIL: No contractions found")
        validation_passed = False

    # Check 3: Text starts with expected pattern
    if plaintext.startswith("In the"):
        print("✅ PASS: Text starts with 'In the' as expected")
    else:
        print("❌ FAIL: Unexpected text beginning")
        validation_passed = False

    # Check 4: Known names present
    known_names = ["Tsunade", "Hokage", "Jiraiya"]
    found_names = [name for name in known_names if name in plaintext]
    if len(found_names) >= 2:
        print(f"✅ PASS: Known character names found: {', '.join(found_names)}")
    else:
        print("⚠️  WARNING: Expected character names not fully present")

    print("\n" + "=" * 70)
    if validation_passed:
        print("🎯 VERIFICATION RESULT: ✅ SOLUTION VALIDATED")
    else:
        print("🎯 VERIFICATION RESULT: ❌ SOLUTION NEEDS REVIEW")
    print("=" * 70)

    return plaintext


if __name__ == "__main__":
    main()
