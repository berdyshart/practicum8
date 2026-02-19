text = input()
black_list = ""
for ch in text:
    if ch not in black_list:
        if text.count(ch) == 3:
            print(ch)
            break
        else:
            black_list += ch

