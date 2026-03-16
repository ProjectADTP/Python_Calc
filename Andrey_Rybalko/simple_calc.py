def get_number():
    print("Введите первое целое число", end=": ")
    try:
        number = int(input())
    except ValueError:
        print("Ошибка! Необходимо ввести целое число")
        exit()

    return number

first_number, second_number = get_number(), get_number()
print("Результата сложения чисел: ", first_number + second_number, end = "\n\n")

first_number, second_number = get_number(), get_number()
print("Результата вычитания чисел: ", first_number - second_number, end = "\n\n")

first_number, second_number = get_number(), get_number()
print("Результата умножения чисел: ", first_number * second_number, end = "\n\n")

first_number, second_number = get_number(), get_number()

try:
    result = first_number / second_number
except ZeroDivisionError:
    print("Ошибка! Попытка деления на 0!")
else:
    print("Результата деления чисел: ", result)