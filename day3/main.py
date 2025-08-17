print("Привет! Эта программа решает квадратные уравнения вида ax^2 + bx + c = 0")

first_time = True

while True:
    if first_time:
        answer = input("Хотите решить уравнение? (да/нет): ")
        first_time = False
    else:
        answer = input("Хотите решить ещё уравнение? (да/нет): ")

    if answer == "да":
        a = int(input("Введите коэффициент a: "))
        b = int(input("Введите коэффициент b: "))
        c = int(input("Введите коэффициент c: "))

        D = b*b - 4*a*c
        print("Дискриминант D =", D)

        if D > 0:
            x1 = (-b + D**0.5) / (2*a)
            x2 = (-b - D**0.5) / (2*a)
            print("Два корня: x1 =", x1, ", x2 =", x2)
        elif D == 0:
            x = -b / (2*a)
            print("Один корень: x =", x)
        else:
            print("Действительных корней нет")

    elif answer == "нет":
        print("Хорошо, до свидания!")
        break
    else:
        print("Пожалуйста, ответьте 'да' или 'нет'.")
