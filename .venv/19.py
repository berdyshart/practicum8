VOWELS = "аеёиоуыэюя"
CONSONATS = "бвгджзйклмнпрстфхцчшщ"
text = (
    "Лорем Ипсум — это просто фиктивный текст, используемый в полиграфической "
    "и издательской индустрии. Лорем Ипсум  является стандартным фиктивным "
    "текстом в этой отрасли с 1500-х годов, когда неизвестный печатник взял "
    "набор шрифтов и перемешал их, чтобы создать образец шрифтов. Он "
    "сохранился не только на протяжении пяти веков, но и пережил переход к "
    "электронной верстке, оставаясь по сути неизменным. Он стал популярен в "
    "1960-х годах с выпуском листов Летрасет, содержащих отрывки Лорем "
    "Ипсум , а в последнее время — благодаря программам настольной "
    "издательской системы, включающим версии Лорем Ипсум."
)
def split_word(word, length):
    syllables = []
    current_syllable = ""
    i = 0
    while i < len(word):
        ch = word[i]
        current_syllable += ch
        if ch.lower() in VOWELS:
            if i == 0:
                if word[i+1].lower() in CONSONATS:
                    current_syllable += word[i+1]
                    i += 1
            syllables.append(current_syllable)
            current_syllable = ""
        i += 1
    if len(current_syllable) > 0:
        if len(current_syllable) == 1:
            syllables[-1] += current_syllable
        else:
            syllables.append(current_syllable)

    counter = 0
    i1, i2 = "", ""
    for counter in range(len(syllables)):
        if len(i1 + syllables[counter]) < length:
            i1 += syllables[counter]
        else:
            break
    if len(i1) > 0:
        i1 += "-"
    return i1, "".join(syllables[counter:])

num = int(input())
text = text.split(" ")
string = ""
for i in text:
    if len(string + i + " ") <= num:
        string += i + " "
    else:
        if len(i) == 1:
            print(string)
            string = i
        else:
            i1, i2 = split_word(i, num-len(string))
            string += i1
            print(string)
            string = ""
            if len(string + i2 + " ") <= num:
                string += i2 + " "
            else:
                i1, i2 = split_word(i2, num-len(string))
                string += i1
                print(string)
                string = ""
                if len(string + i2 + " ") <= num:
                    string += i2 + " "
print(string)





