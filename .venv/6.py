sentence = input()[:-1].lower().split()
chr = sentence[-1][0].upper()
sentence[-1] = sentence[-1][1:]
sentence = sentence[::-1]
print(chr + " ".join(sentence) + ".")
