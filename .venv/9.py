sentence = input()[:-1].split()
length = len(sentence)
for i1 in range(length - 1):
    word1 = sentence[i1]
    for i2 in range(i1 + 1, length):
        if word1 == sentence[i2]:
            print(word1)
            break

