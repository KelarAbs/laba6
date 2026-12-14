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
            country = input("Введите название одной страны: ").strip()
            if country=="":
                print("Пустой ввод! Попробуйте ещё раз.")
                continue
            if not country.replace(" ","").replace('-','').isalpha():
                print("Введено число или недопустимые символы! Введите название буквами.")
                continue
            if country in capitals:
                print("Такая страна уже есть, введите другую")
                continue
            break
        while True:
            cap = input("Введите название одной столицы ").strip()
            if cap=="":
                print("Пустой ввод! Попробуйте ещё раз.")
                continue
            if not cap.replace(" ","").replace('-','').isalpha():
                print("Введено число или недопустимые символы! Введите название буквами.")
                continue
            if cap in capitals.values():
                print("Такая столица уже есть, введите другую")
                continue
            break
        capitals[country]=cap
    return capitals

def opredelitel(capitals):
    print(f"Доступные страны: {', '.join(capitals.keys())} ")
    while True:
        name = input("Введите название одной из доступных стран: ").strip()
        if not name:
            print("Пустой ввод! Попробуйте ещё раз.")
            continue
        if not name.replace(' ','').replace('-','').isalpha():
            print("Введено число или недопустимые символы! Введите название буквами.")
            continue
        if name not in capitals:
            print("Такой страны нет в списке!")
            continue
        break
    return capitals[name]

def Main():
    print("\t\tВыберете действие")
    print("Запустить алгоритм - 1")
    print("Выход - 2")
    while True:
        vibor = input("Введите номер действия:  ")
        if vibor=='':
            print("Пустой ввод! Попробуйте ещё раз.")
            continue
        try:
            vibor = int(vibor)
        except (ValueError,EOFError):
            print("Введено число или недопустимые символы! Введите название буквами.")
            continue
        break
    if vibor==1:
        res1 = N()
        res2 = MakeCaps(res1)
        res3 = opredelitel(res2)
        print(res3)

    if vibor==2:
        print("Завершение работы")

Main()
