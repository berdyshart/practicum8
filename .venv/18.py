num = int(input())
text = input()
words = text.split()
string = ""

for word in words:
    if len(string + word) + 1 <= num:
        string += word + " "
    else:
        print(string)
        string = word

print(string)
