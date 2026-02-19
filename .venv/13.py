def ishappynum(num):
    if len(num) % 2 != 0:
        return False
    elif sum([int(i) for i in range(len(num) // 2)]) != \
            sum([int(i) for i in range(len(num) // 2)]):
        return False
    return True

counter = 1
num = input()
while not(ishappynum(num)):
    counter += 1
    num = input()
print(counter)

