def N():
    while True:
        n = (input("Введите кол-во стран: "))
        if n=='':
            print("Пустой ввод! Попробуйте ещё раз.")
            continue
        try:
            n = int(n)
        except (ValueError,EOFError):
            print("Введено число или недопустимые символы! Введите название буквами.")
            continue
        break
    return n


def MakeCaps(n):
    capitals={}
    for i in range(n):
        while True:
            country = input("Введите название одной страны ")
            if country=="":
                print("Пустой ввод! Попробуйте ещё раз.")
                continue
            if not country.isalpha():
                print("Введено число или недопустимые символы! Введите название буквами.")
                continue
            break
        while True:
            cap = input("Введите название одной столицы ")
            if cap=="":
                print("Пустой ввод! Попробуйте ещё раз.")
                continue
            if not cap.isalpha():
                print("Введено число или недопустимые символы! Введите название буквами.")
                continue
            break
        capitals[country]=cap
    return capitals

def opredelitel(capitals):
    while True:
        name = input("Введите название одной из доступных стран: ")
        if not name:
            print("Пустой ввод! Попробуйте ещё раз.")
            continue
        if not name.isalpha():
            print("Введено число или недопустимые символы! Введите название буквами.")
            continue
        if name not in capitals:
            print("Такой страны нет в списке!")
            continue
        break
    return capitals[name]


res1 = N()
res2 = MakeCaps(res1)
res3 = opredelitel(res2)
print(res3)