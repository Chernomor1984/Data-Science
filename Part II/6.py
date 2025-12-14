# Напишите программу, которая будет переворачивать заданную строку.
string = "Привет, как дела?"
reverted = "".join(list(string))[::-1]
print(f"reverted: {reverted}")