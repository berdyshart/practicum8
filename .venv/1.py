st = input()
counter = 0
temp = 0
for ch in range(len(st)):
    if st[ch] == " ":
        if temp == 0: temp = 1
    elif temp == 1:
        counter += 1
        temp = 0
if temp == 1:
    counter += 1
print(counter)


