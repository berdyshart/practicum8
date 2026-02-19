str1 = input()
str2 = input()
str3 = input()
str_all = str1 + str2 + str3
black_list = ""
for ch in str_all:
    if ch not in black_list:
        if str1.count(ch) + str2.count(ch) + str3.count(ch) == 1:
            print(ch)
        else:
            black_list += ch