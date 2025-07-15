def checkDigitPowers(num, pow):
    sum = 0

    for x in str(num):
        sum += int(x) ** pow

    return num == sum

def findUpperBound(pow):
    digits = 1

    while digits * 9**pow > 10**digits - 1:
        digits += 1

    return 10**(digits + 1)

def main():
    pow = 5
    canBeWrittenAsSum = []
    for i in range(10, findUpperBound(pow)):
        if checkDigitPowers(i, pow):
            canBeWrittenAsSum.append(i)

    print(canBeWrittenAsSum)
    print(sum(canBeWrittenAsSum))

if __name__ == "__main__":
    main()

# [4150, 4151, 54748, 92727, 93084, 194979]
# 443839
