"""
Напишите программу, которая считывает со стандартного ввода целые числа, по одному числу в строке, и после первого введенного нуля выводит сумму полученных на вход чисел.

Например: для последовательности 5, 2, 1, 0 результат должен быть 8
"""
inputList = []
inputNumber = 1

while inputNumber != 0:
    inputNumber = int(input())
    inputList.append(inputNumber)

print(f"input numbers = {inputList}, sum = {sum(inputList)}")
