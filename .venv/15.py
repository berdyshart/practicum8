print('Ведущий вводит число.')
word = input()
length = len(word)
print('\n' * 25)
print('Игрок пытается отгадать число:')
cows, bulls = '', 0
for _ in range(10):
    ans = input()
    for ch in range(min(length, len(ans))):
        if ans[ch] == word[ch]:
            bulls += 1
        elif ans[ch] in word and ans[ch] not in cows:
            cows += ans[ch]
    print(f'Быков: {bulls}, коров: {len(cows)}')
    if bulls == length:
        print("Победа!")
        break
    cows, bulls = '', 0
else:
    print("Проигрыш!")

