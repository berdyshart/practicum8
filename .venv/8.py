sentence = input()[:-1].split()
sentence.sort(key = lambda x: len(x))
print(" ".join(sentence) + ".")
