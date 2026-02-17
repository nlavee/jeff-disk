#!/usr/bin/env python3
"""
Deep pattern analysis for cipher identification
"""
import json
import re

with open('notes/data/example_metadata.json', 'r') as f:
    data = json.load(f)

text = data['full_text']

print("=== PATTERN DEEP DIVE ===\n")

# Look for single-letter words
words = text.split()
single_letter = [w for w in words if len(w) == 1 and w.isalpha()]
print(f"1. SINGLE-LETTER WORDS: {single_letter}")
print(f"   In English, these are usually 'I' or 'a'")
print(f"   Most common: {max(set(single_letter), key=single_letter.count) if single_letter else 'None'}")

# Look for 2-letter words
two_letter = [w for w in words if len(w) == 2 and w.isalpha()]
print(f"\n2. TWO-LETTER WORDS (first 30): {two_letter[:30]}")
print(f"   Common English: of, to, in, it, is, be, as, at, so, we, he, by, or, on, do, if, me, my, up, an, go, no, us, am")

# Look for 3-letter words
three_letter = [w for w in words if len(w) == 3 and w.isalpha()]
print(f"\n3. THREE-LETTER WORDS (first 30): {three_letter[:30]}")
print(f"   Common English: the, and, for, are, but, not, you, all, can, had, her, was, one, our, out, day, get, has, him, his, how, man, new, now, old, see, two, way, who, boy")

# Analyze repeated trigrams in context
print("\n4. REPEATED TRIGRAM CONTEXTS:")
trigrams = data['metrics']['top_trigrams']
for trigram, count in list(trigrams.items())[:5]:
    # Find all occurrences with context
    pattern = re.compile(f'\\S*{trigram}\\S*')
    matches = pattern.findall(text)
    print(f"\n   '{trigram}' ({count} times): {matches[:5]}")

# Look for apostrophes (contractions)
apostrophe_words = [w for w in words if "'" in w]
print(f"\n5. WORDS WITH APOSTROPHES: {apostrophe_words}")
print(f"   These suggest contractions like: it's, don't, can't, I'll, we're, etc.")

# Check for double letters
alpha_only = ''.join(c for c in text if c.isalpha())
doubles = []
for i in range(len(alpha_only) - 1):
    if alpha_only[i] == alpha_only[i+1]:
        doubles.append(alpha_only[i:i+2])
from collections import Counter
double_counts = Counter(doubles)
print(f"\n6. DOUBLE LETTERS: {double_counts.most_common(10)}")
print(f"   English common doubles: ll, ee, ss, oo, tt, ff, rr, nn, pp, cc")

# Sentence structure
sentences = [s.strip() for s in text.split('.') if s.strip()]
print(f"\n7. SENTENCE COUNT: {len(sentences)}")
print(f"   Average words per sentence: {len(words) / len(sentences):.1f}")
print(f"   First sentence: {sentences[0] if sentences else 'N/A'}")
print(f"   Last sentence: {sentences[-1] if sentences else 'N/A'}")

# Check for common word patterns
print("\n8. POTENTIAL COMMON WORD MAPPINGS:")
print("   Looking for 'the' (most common 3-letter word):")
# If 'the' maps to something, it should appear frequently
three_letter_freq = Counter(three_letter)
print(f"   Most common 3-letter: {three_letter_freq.most_common(5)}")

print("\n   Looking for 'and' (common connector):")
print(f"   Candidates: {three_letter_freq.most_common(5)}")

# Check if there are numbers or special characters that might be hints
special = [c for c in text if not c.isalnum() and c not in [' ', '\n', '.', ',', "'", '-']]
print(f"\n9. SPECIAL CHARACTERS: {set(special)}")
if '¢' in special:
    print("   NOTE: '¢' (cent symbol) detected - may be OCR error or deliberate marker")
