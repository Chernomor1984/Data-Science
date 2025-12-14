"""
Вам необходимо реализовать игру "Угадай слово". 
Программа должна случайным образом выбирать одно из слов: "яблоко", "банан", "вишня", "виноград" или "апельсин". 
Затем игрок должен угадать это слово, вводя буквы по одной. 
Если введенная буква присутствует в загаданном слове, она должна отобразиться на своем месте в угадываемом слове. 
Если буква не присутствует, игрок теряет одну попытку. 
Игра продолжается до тех пор, пока игрок не угадает слово или не закончатся попытки. 
Если игрок угадывает слово, программа должна вывести сообщение о победе. 
Если попытки закончились, программа должна вывести сообщение о проигрыше и показать загаданное слово.
"""
import random

def formString(word: str, guessed: list):
    letters = list(word)
    result = ""

    for letter in letters:
        if letter in guessed:
            result += letter
        else:
            result += "_"
    
    return result

words = ["яблоко", "банан", "вишня", "виноград", "апельсин", "бачата", "пенопласт", "пустыня"]
descriptions = ["фрукт", "фрукт", "фрукт", "фрукт", "фрукт", "танец", "лёгкий материал", "засушливая территория"]
wordsWithDesc = dict(zip(words, descriptions))
chosenWord = random.choice(words)
chosenDesc = wordsWithDesc[chosenWord]
print("Слово состоит из", len(chosenWord), "букв")
print(f"Подсказка: это {chosenDesc}")
numberOfTries = int(input("Введите количество попыток угадать слово: "))
currentTry = 1
isGuessed = False
currentWord = ""
guessedLetters = set()

while currentTry <= numberOfTries:
    currentLetter = input("Введите букву из угадываемого слова: ").lower()

    if currentLetter in guessedLetters:
        print("Вы уже угадывали эту букву. Попробуйте еще раз.")
    elif currentLetter in chosenWord:
        guessedLetters.add(currentLetter)
        currentWord = formString(chosenWord, guessedLetters)
        isGuessed = currentWord.isalpha()

        if isGuessed:
            print(f"Поздравляем! Вы угадали слово {chosenWord} c {currentTry}-й попытки!")
            break
        else:
            print(f"Вы угадали букву {currentLetter}!")
            print(f"Ваше слово теперь выглядит так: {currentWord}!")
    else:
        print(f"Вы не угадали! Буквы {currentLetter} нет в этом слове!")
        print("Осталось попыток:", numberOfTries - currentTry)
        currentTry += 1

if not isGuessed:
    print("Вы исчерпали количество попыток")
    print(f"Загаданное слово было {chosenWord}")

print("Конец игры. Спасибо!")