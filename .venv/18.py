num = int(input())
text = input()
words = text.split()
string = []
length = 0

for word in words:
    if length + len(word) <= num:
        string.append(word)
        length += len(word) + 1
    else:
        n = " " * (num // len(string))
        print(n.join(string))
        string = [word]
        length = len(word)

print(*string)
