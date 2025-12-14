"""
Несколько человек собрались играть в карточную игру. Правила следующие: игроки по очереди тянут 3 карты. Для победы в этой игре сумма очков за набранные карты должна быть минимальна.
Напишите функцию, возвращающую количество очков у игрока-победителя. Количество очков за младшие карты равно их номиналу, а за старшие - от 11 до 14 за карты от валета до туза ('J', 'Q', 'K', 'A') соответственно.
Игроки собрали карты, указанные в следующем списке (i-ый элемент списка содержит набор карт i-го игрока):
[['A', 'J', '2'], ['10', '10', '7'], ['J', 'J', '3'], ['4', 'A', 'A'], ['6', '7', 'A']].
Cколько очков набрал победивший игрок?
"""
# Список карт каждого из игроков
hands_list = [['A', 'J', '2'], ['10', '10', '7'], ['J', 'J', '3'], ['4', 'A', 'A'], ['6', '7', 'A']]
nominal = {
    'J': 11, 
    'Q': 12, 
    'K': 13, 
    'A': 14
}

def calculateCards(cardsList):
    sum = 0
    for card in cardsList:
        try:
            points = int(card)
        except:
            points = nominal[card]
        sum += points
    return sum

def calculateMinPoints(handsList):
    pointsList = [calculateCards(cards) for cards in handsList]
    print(f"pointsList = {pointsList}")
    return min(pointsList)

result = calculateMinPoints(hands_list)
print(f"result = {result}")