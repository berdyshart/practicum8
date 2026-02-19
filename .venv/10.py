sentence = input()[:-1].split()
word = sentence[0]
lengthword = len(word)
sentence = sentence[1:]
length = len(sentence)
for i1 in range(length):
    word_temp = sentence[i1]
    for i2 in range(len(word_temp)):
        if word_temp[i2] in word:
            break
    else:
        print(word_temp)
