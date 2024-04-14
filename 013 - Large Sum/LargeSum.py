f = open("013 - Large Sum/numbers.txt")
numbers = f.read().split("\n")
f.close()

sum = 0
for x in numbers: 
    sum += int(x)

print(sum)