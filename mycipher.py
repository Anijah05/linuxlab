import sys

def cipher(text, shift):
    result = ""
    for ch in text.upper():
        if ch.isalpha():
            result += chr((ord(ch) - ord('A') + shift) % 26 + ord('A'))
    return result

shift = int(sys.argv[1])
for line in sys.stdin:
    encoded = cipher(line, shift)

blocks = [encoded[i:i+5] for i in range(0, len(encoded), 5)]
lines = [' '.join(blocks[i:i+10]) for i in range(0, len(blocks), 10)]
print('\n'.join(lines))
