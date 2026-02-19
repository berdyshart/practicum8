text = input()
counter_open, counter_close = 0, 0
for ch in text:
    if ch == "(":
        counter_open += 1
    elif ch == ")":
        counter_close += 1
if counter_open == counter_close:
    print("Правильно.")
else:
    print("Неправильно.")

