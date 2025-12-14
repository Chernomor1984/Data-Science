# Введите три слова через пробел. Преобразуйте их таким образом, чтобы все буквы стали заглавными 
# и между буквами в каждом слове появились дефисы.
# Например: Вставай на лыжи --> В-С-Т-А-В-А-Й Н-А Л-Ы-Ж-И
import re

inputText = input("Введите три слова через пробел: ")
letters = list(re.sub(r'\s+', '', inputText).upper())
modifiedText = "-".join(letters)
print(f"{inputText} --> {modifiedText}")