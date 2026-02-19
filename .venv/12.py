import keyword

name = input()
if keyword.iskeyword(name):
    print("No")
elif name.isidentifier():
    print("Yes")
else:
    print("No")