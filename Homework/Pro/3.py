"""
Напишите функцию, которая принимает один параметр (год) и определяет, является ли этот год високосным.
Напомним, что високосными годами считаются те, порядковый номер которых либо кратен 4, но при этом не кратен 100, 
либо кратен 400 (например, 2000-й год являлся високосным, а 2100-й будет не високосным годом).
Программа должна корректно работать на числах 1900 ≤ n ≤ 3000.
Функция должна вывести на экран "Високосный" в случае, если год является високосным и "Обычный" в противном случае.
"""
yearsRange = range(1900, 3001)
years = [year for year in yearsRange]
inputYear = None

class InvalidRange(Exception):
    pass

while inputYear is None:
    try:
        inputYear = int(input("Введите год в диапазоне от 1900 до 3000 включительно, чтобы узнать, високосный он или нет: "))

        if inputYear not in yearsRange:
            inputYear = None
            raise InvalidRange("Неверный диапазон")
    except ValueError:
        print("Вы ввели невалидное значение. Попробуйте ещё раз")
    except InvalidRange:
        print("Вы ввели год за пределами допустимого диапазона. Попробуйте ещё раз")

isMultipleOf = lambda value, number: value % number == 0
isLeap = (isMultipleOf(inputYear, 4) and not isMultipleOf(inputYear, 100)) or isMultipleOf(inputYear, 400)
text = "високосный" if isLeap else "обычный"
print(f"{inputYear} {text}")