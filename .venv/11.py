cities = input().split()
length = len(cities)
for i1 in range(length - 1):
    if cities[i1][-1] != cities[i1 + 1][0]:
        if i1 % 2 == 0:
            print("Петя выиграл")
        else:
            print("Вася выиграл")
        break
else:
    if (length - 1) % 2 == 0:
        print("Петя выиграл")
    else:
        print("Вася выиграл")
