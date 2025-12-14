# Напишите программу, которая будет генерировать случайный пароль заданной длины.

import random
characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890!@#$%^&*()_-+="
validInput = False
password = ""

while not validInput:
    try:
        passwordLength = int(input("Введите длину пароля:"))
        validInput = True
    except:
        print("Введённый текст не является числом")

for _ in range(passwordLength):
    password += random.choice(characters)

print(f"сгенерированный пароль: {password}")