purchases = [
    1200, 800, 468, 235, 5800, 1350, 110, 243,
    767, 3500, 5400, 4389, 3690, 2420, 894,
    1766, 2100, 450, 328, 1890, 233, 766, 1765,
    237, 679, 1983, 389, 1760, 2100, 253, 789
]

currentIndex = 0
total = 0

while currentIndex < len(purchases):
    total += purchases[currentIndex]
    currentIndex += 1
print(f"total = {total}")

total = 0

for purchase in purchases:
    total += purchase
print(f"total = {total}")

total = sum(purchases)
print(f"total = {total}")