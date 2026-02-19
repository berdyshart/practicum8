word = input()
length = len(word)
hint = input()
print('\n' * 25)
print(hint)
word_hidden = '*' * length
for _ in range(10):
    if input('Буква или слово (0 или 1)?') == '0':
        letter = input()
        word_hidden_new = ""
        for ch in range(length):
            if word[ch] == letter:
                word_hidden_new += letter
            else:
                word_hidden_new += word_hidden[ch]
        word_hidden = word_hidden_new
        print(word_hidden)
        if word_hidden == word:
            print("Победа!")
            break
    else:
        answer = input()
        if word == answer:
            print("Победа!")
        else:
            print("Проигрыш!")
        break
else:
    print("Проигрыш!")

