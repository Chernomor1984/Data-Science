# Напишите программу, которая будет считать количество слов в заданном предложении.

# Ваш код
def countNumberOfWords(text: str):
    return len(list(text.split(" ")))

sentence = "Мой дядя самых честных правил"
print(f"number of words in text {sentence} = {countNumberOfWords(sentence)}")