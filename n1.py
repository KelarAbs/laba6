def Mwriter():
    while True:
        try:
            m = int(input("Введите размер массива: "))
            if m<=0:
                print("Размер массива не может быть меньше нуля")
                continue
            break
        except ValueError:
            print("Неверно введенный размер массива")
            continue
    return m



def generatorfunc(m):
    from random import random,randint
    arr = [[randint(1,500) for i in range(m)] for i in range(m)]
    return arr



def sortirovkarr(arr):
    finarr = [i[:] for i in arr]
    for i in range(len(finarr)-1):
        for j in range(len(finarr)-1-i):
            if finarr[0][j]<finarr[0][j+1]:
                for k in range(len(finarr)):
                    finarr[k][j], finarr[k][j+1] =finarr[k][j+1], finarr[k][j]
    return finarr
    

res1 = Mwriter()

res2 = generatorfunc(res1)

res3 = sortirovkarr(res2)
print(f"\n\nРазмер массива: {res1}\n")
print("Исходный массив:")
for i in range(res1):
    print(f'{res2[i]}') 
print('')
print("Итоговый массив:")
for i in range(res1):
    print(f'{res3[i]}')

