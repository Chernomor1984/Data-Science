loopValue = 0
numberOfHeads = 9
cutHeads = 0

while loopValue < 6:
  loopValue += 1
  cutHeads += numberOfHeads
  numberOfHeads *= 2

print(f"final count of hidra's heads: {cutHeads}")