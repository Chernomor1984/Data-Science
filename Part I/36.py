"""
Вы - тренер футбольной команды и по результатам сезона решили наградить игроков, забивших не менее 60 голов. 
Используя исходный словарь, создайте словарь с игроками, которых следует наградить, и в бланк ответа внесите суммарное количество голов, которое забили эти игроки.
"""
scores = {
    'Lionel Messi': 75,
    'Zlatan Ibrahimovic': 58,
    'Robert Lewandowski': 33,
    'Cristiano Ronaldo': 28,
    'Karim Benzema': 62,
    'Vasili Berezutski': 1,
    'Neymar': 70,
    'Edinson Cavani':45,
    'Toni Kroos': 13,
    'Thiago Silva': 20,
    'Gianluigi Buffon': 0
}

topScores = { key:value for (key, value) in scores.items() if value > 59 }
print(f"topScores: {topScores}")
totalGoals = 0

for goals in topScores.values():
    totalGoals += goals

print(f"totalGoals: {totalGoals}")