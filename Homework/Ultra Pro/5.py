"""
Есть план этажа здания. На этом этаже 4 комнаты (1, 2, 3, 4), все выходят в общий коридор. 
Комнаты не сообщаются между собой: чтобы перейти из одной комнаты в любую другую, нужно пройти через коридор.
Создайте функцию, которая будет проверять, возможен ли переданный ей путь по комнатам. Коридор будет обозначаться буквой «H» (Hall).

Путь может начинаться или кончаться в коридоре.
В качестве инпута будут передаваться только цифры 1-4 и/или буква «H».
Комнаты не будут повторяться.
"""
import re

def validate(route):
    pattern = r"(H\d?)+|(\dH?)+"
    return bool(re.fullmatch(pattern, route))

validRoute = "H1H3H4"
isValid = validate(validRoute)
print(f"Is route {validRoute} valid? {isValid}")
validRoute = "1H3H4H"
isValid = validate(validRoute)
print(f"Is route {validRoute} valid? {isValid}")
noValidRoute = "J1A3H4"
isValid = validate(noValidRoute)
print(f"Is route {noValidRoute} valid? {isValid}")