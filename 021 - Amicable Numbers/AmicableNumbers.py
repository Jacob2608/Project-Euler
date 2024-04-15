#finds and returns the sum of all proper divisors below a number
def divisorSum(num):
    sum = 0
    for i in range (1, int(num ** 0.5) + 1):
        if num % i == 0:
            sum += i
            if num / i != i and num / i != num:
                sum += num / i
    return int(sum)

checked = [] #so we don't add certain numbers again
sum = 0
for i in range (10000):
    dSum = divisorSum(i)
    if i == divisorSum(dSum) and i != dSum and i not in checked:
        checked.append(dSum)
        sum += i + dSum 

print(sum)