f = open("022 - Names Scores/names.txt")
names = f.read().split(",")
f.close()

names.sort()

score = 0
for i in range (len(names)):
    nameScore = 0
    for x in names[i]:
        if x != "\"":
            nameScore += ord(x) - 64
    score += nameScore * (i + 1)

print(score)