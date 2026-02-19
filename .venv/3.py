text = input()
st = ""
for ch in text:
    if ch not in st:
        st += ch
print(len(st))