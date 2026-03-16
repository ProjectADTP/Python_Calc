def enter_numbers():
    print("Введите первое целое число", end=": ")
    try:
        first = int(input())
    except ValueError:
        print("Ошибка! Необходимо ввести целое число")
        exit()

    print("Введите второе целое число", end=": ")
    try:
        second = int(input())
    except ValueError:
        print("Ошибка! Необходимо ввести целое число")
        exit()

    return first, second

first_number, second_number = enter_numbers()
print("Результата сложения чисел: ", first_number + second_number, end = "\n\n")

first_number, second_number = enter_numbers()
print("Результата вычитания чисел: ", first_number - second_number, end = "\n\n")

first_number, second_number = enter_numbers()
print("Результата умножения чисел: ", first_number * second_number, end = "\n\n")

first_number, second_number = enter_numbers()

try:
    result = first_number / second_number
except ZeroDivisionError:
    print("Ошибка! Попытка деления на 0!")
else:
    print("Результата деления чисел: ", result)