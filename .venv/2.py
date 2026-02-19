st = input()
counter = 0
temp = 0
for ch in range(len(st)-1):
    if st[ch] == st[ch+1]:
        if temp == 0: temp = 1
    elif temp == 1:
        counter += 1
        temp = 0
if temp == 1: counter += 1
print(counter)


