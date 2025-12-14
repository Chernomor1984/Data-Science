text = input()
print(f"Вы ввели число {text}")
num = int(text)

# количество игроков чётное
if num % 2 == 0:
  if 5 <= num <= 10:
    print('Начинаем игру')
  elif num > 10:
    print("Придётся разделиться на 2 группы")
  elif num < 5:
    print("Зовём еще друзей!")
else:
  print("Пойду позову еще одного друга")