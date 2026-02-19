sentence = input()[:-1]
min_length = len(sentence)
counter = 0
for ch in sentence:
    if ch != " ":
        counter += 1
    else:
        if counter != 0 and counter < min_length:
            min_length = counter
            counter = 0
print(min_length)