"""
Напишите функцию простейшего калькулятора. 
Пользователь вводит число a, число b и вид арифметической операции над ними. Функция возвращает результат вычисления.
"""
from enum import Enum

class ArithmeticOperations(Enum):
    addition = "+"
    subtraction = "-"
    multiplication = "*"
    division = "/"
    undefined = ""

class UnknownArithmeticOperation(Exception):
    pass

shouldContinue = True

def readValue(inputText):
    value = None

    while value is None:
        try:
            value = float(input(inputText))
        except ValueError:
            print("Введённое значение не является числом. Повторите попытку")

    return value

def readArithmeticOperation(inputText):
    operation = ArithmeticOperations.undefined

    while operation is ArithmeticOperations.undefined:
        try:
            op = input(inputText)
            
            match op:
                case "+":
                    operation = ArithmeticOperations.addition
                case "-":
                    operation = ArithmeticOperations.subtraction
                case "*":
                    operation = ArithmeticOperations.multiplication
                case "/":
                    operation = ArithmeticOperations.division
                case _:
                    raise UnknownArithmeticOperation("Неизвестная арифметическая операция")
        except UnknownArithmeticOperation:
            print("Неизвестная арифметическая операция. Допустимые операции: +, -, *, :. Повторите попытку")

    return operation

lambda_addition = lambda a, b: a + b
lambda_subtraction = lambda a, b: a - b
lambda_multiplication = lambda a, b: a * b
lambda_division = lambda a, b: a / b

def calculate(value1, value2, operation):
    match operation:
        case ArithmeticOperations.addition:
            return lambda_addition(value1, value2)
        case ArithmeticOperations.subtraction:
            return lambda_subtraction(value1, value2)
        case ArithmeticOperations.multiplication:
            return lambda_multiplication(value1, value2)
        case ArithmeticOperations.division:
            return lambda_division(value1, value2)

while shouldContinue:
    inputValue1 = readValue("Введите первое число: ")
    inputValue2 = readValue("Введите второе число: ")
    inputOperation = readArithmeticOperation("Введите операцию над числами. Допустимые операции: '+', '-', '*', '/': ")
    result = calculate(inputValue1, inputValue2, inputOperation)
    print(f"{inputValue1} {inputOperation.value} {inputValue2} = {result}")
    userInput = input("Введите 'y' для повторного ввода данных. Любой другой символ - для завершения работы программы: ")
    shouldContinue = True if userInput.lower() == "y" else False
