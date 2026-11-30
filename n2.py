def opredelitel():
    capitals = {"Россия":"Москва","США":"Вашингтон","ФРГ":"Берлин","Япония":"Токио","КНР":"Пекин"}
    while True:
        name = input("Введите название одной из доступных стран(Россия, США, ФРГ, Япония, Токио): ")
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

print(opredelitel())