"""
Напишите программу , которая запрашивает у пользователя длинную строку, содержащую несколько слов. 
Выведите на экран исходную строку, в которой слова идут в обратном порядке. Например: My name is Michele - Michele is name My
"""
inputText = input()
print(f"Введённый текст: {inputText}")
reversedInputText = " ".join(inputText.split()[::-1])
print(f"Перевёрнутый текст: {reversedInputText}")
print(type(reversedInputText))
