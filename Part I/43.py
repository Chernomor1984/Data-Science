"""
Сгенерируйте случайное число от 1 до 9 (включая 1 и 9) при помощи rd = np.random.randint(1, 9). 
Попросите пользователя угадать число, а затем скажите ему, угадал ли он число, ошибся в меньшую сторону или в большую.
"""
import numpy as np

random = np.random.randint(1, 9)
print(f"random = {random}")
inputNum = int(input("Угадайте число: "))
match = random == inputNum

while not match:
    if inputNum < random:
      print("Ваше число меньше заданного!")
    elif inputNum > random:
      print("Ваше число больше заданного!")
    else:
      match == True
      break

    inputNum = int(input("Угадайте число: "))

print("Вы угадали!")