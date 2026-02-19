NUMS = '0123456789'
OPERATORS = '()+-*/'


def mult_div(math_exp):
    iterator = 0
    while iterator < len(math_exp):
        if math_exp[iterator] == '*':
            result = float(math_exp[iterator - 1]) * \
                     float(math_exp[iterator + 1])
            math_exp[iterator - 1:iterator + 2] = [result]
        elif math_exp[iterator] == '/':
            result = float(math_exp[iterator - 1]) / \
                     float(math_exp[iterator + 1])
            math_exp[iterator - 1:iterator + 2] = [result]
        else:
            iterator += 1
    return math_exp


def add_sub(math_exp):
    iterator = 0
    while iterator < len(math_exp):
        if math_exp[iterator] == '+':
            result = float(math_exp[iterator - 1]) + \
                     float(math_exp[iterator + 1])
            math_exp[iterator - 1:iterator + 2] = [result]
        elif math_exp[iterator] == '-':
            result = float(math_exp[iterator - 1]) - \
                     float(math_exp[iterator + 1])
            math_exp[iterator - 1:iterator + 2] = [result]
        else:
            iterator += 1
    return math_exp


def stables(math_exp): pass



def evaluation(math_exp: list):
    while '(' in math_exp or ')' in math_exp:
        counter = 0
        op, cl = 0, 0
        for ch in range(len(math_exp)):
            if math_exp[ch] == '(':
                op = ch
            elif math_exp[ch] == ')':
                cl = ch
                break
        math_exp[op:cl + 1] = evaluation(math_exp[op + 1:cl])

    if '*' in math_exp or '/' in math_exp:
        math_exp = mult_div(math_exp)

    if '+' in math_exp or '-' in math_exp:
        math_exp = add_sub(math_exp)

    return math_exp






math_expression = input()
math_exp = []
num_temp = ''
for ch in math_expression:
    if ch in OPERATORS:
        if num_temp != '':
            math_exp.append(num_temp)
            num_temp = ''
        math_exp.append(ch)
    elif ch in NUMS:
        num_temp += ch
if num_temp != '': math_exp.append(num_temp)
while len(math_exp) != 1:
    math_exp = evaluation(math_exp)
print(*math_exp)



