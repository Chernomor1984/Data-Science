# Напишите функцию, которая выбирает 2-х значные числа из списка с помощью функции filter и возвращает результат новым списком.
lst = [96, 186, 11, 116, 183,  95, 181, 95, 55, 128, 54, 24, 21, 198, 118, 46, 166, 137, 24]
isNumberDoubleDigit = lambda a: len(str(a)) == 2
doubleDigitList = list(filter(isNumberDoubleDigit, lst))
print(doubleDigitList)