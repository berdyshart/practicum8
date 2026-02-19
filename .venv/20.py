dictionary1_9 = {
    '1': 'один',
    '2': 'два',
    '3': 'три',
    '4': 'четыре',
    '5': 'пять',
    '6': 'шесть',
    '7': 'семь',
    '8': 'восемь',
    '9': 'девять'
}

dictionary11_19 = {
    '11': 'одиннадцать',
    '12': 'двенадцать',
    '13': 'тринадцать',
    '14': 'четырнадцать',
    '15': 'пятнадцать',
    '16': 'шестнадцать',
    '17': 'семнадцать',
    '18': 'восемнадцать',
    '19': 'девятнадцать'
}

dictionary10_99 = {
    '1': 'десять',
    '2': 'двадцать',
    '3': 'тридцать',
    '4': 'сорок',
    '5': 'пятьдесят',
    '6': 'шестьдесят',
    '7': 'семьдесят',
    '8': 'восемьдесят',
    '9': 'девяносто'
}

dictionary100_999 = {
    '1': 'сто',
    '2': 'двести',
    '3': 'триста',
    '4': 'четыреста',
    '5': 'пятьсот',
    '6': 'шестьсот',
    '7': 'семьсот',
    '8': 'восемьсот',
    '9': 'девятьсот'
}


def from_one_to_thousand(num: str):
    result = ""
    length = len(num)
    itrt = length - 1
    while itrt >= 0:
        if itrt == length - 1 and num[itrt] != "0":
            result = dictionary1_9[num[itrt]]
        elif itrt == length - 2 and num[itrt] != "0":
            result = dictionary10_99[num[itrt]] + " " + result
            if num[itrt:] in dictionary11_19:
                result = dictionary11_19[num[itrt:]]
        elif itrt == length - 3 and num[itrt] != "0":
            result = dictionary100_999[num[itrt]] + " " + result
        itrt -= 1
    return result


def from_thousand_to_million(num: str):
    result = from_one_to_thousand(num[-3:])
    num_left = num[:-3]
    temp = from_one_to_thousand(num_left)
    if int(num_left[-1]) == 1:
        temp = temp[:-2]
        temp += "на тысяча"
    elif int(num_left[-1]) == 3:
        temp += " тысячи"
    elif 1 < int(num_left[-1]) < 5:
        temp = temp[:-1]
        temp += "и тысячи"
    else:
        temp += " тысяч"
    result = temp + " " + result
    return result

def from_million(num: str):
    result = from_thousand_to_million(num[-6:])
    num_left = num[:-6]
    temp = from_one_to_thousand(num_left)
    if int(num_left[-1]) == 1:
        temp += " миллион"
    elif 1 < int(num_left[-1]) < 5:
        temp += " миллиона"
    else:
        temp += " миллионов"
    result = temp + " " + result
    return result

def evaluation(num: str):
    result = ""
    if len(num) < 4:
        result = from_one_to_thousand(num)
    elif len(num) < 7:
        result = from_thousand_to_million(num)
    else:
        result = from_million(num)
    return result


num = "5456789"
print(evaluation(num))

