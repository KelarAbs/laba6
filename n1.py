def Mwriter():
    while True:
        try:
            m = int(input("Введите размер матрицы: "))
            if m<=0:
                print("Размер матрицы не может быть меньше нуля")
                continue
            break
        except (ValueError,EOFError):
            print("Неверно введенный размер матрицы")
            continue
    return m




def generatorfunc(m):
    from random import randint
    arr = [[randint(1,500) for i in range(m)] for i in range(m)]
    return arr



def sortirovkarr(arr):
    finarr = [i[:] for i in arr]
    for i in range(len(finarr)-1):
        for j in range(len(finarr)-1-i):
            if finarr[0][j]<finarr[0][j+1]:
                for k in range(len(finarr)):
                    finarr[k][j], finarr[k][j+1] = finarr[k][j+1], finarr[k][j]
    return finarr
    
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
        res1 = Mwriter()
        res2 = generatorfunc(res1)
        res3 = sortirovkarr(res2)

        print(f"\n\nРазмер матрицы: {res1}\n")
        print("Исходная матрица:")

        for i in range(res1):
            print(f'{res2[i]}') 

        print('')

        print("Итоговая матрица:")

        for i in range(res1):
            print(f'{res3[i]}')

    if vibor==2:
        print("Завершение работы")
        return 0


Main()