#returns true if the sum of the proper divisors of a number is greater than it, false if not
def abundant(num):
    sum = 0
    for i in range (1, int(num ** 0.5) + 1):
        if num % i == 0:
            sum += i
            if num / i != i and num / i != num:
                sum += num / i
            if sum > num: #this is for increased efficiency
                return True
    return sum > num

#returns true if it can be witten as the sum of two abundant numbers, false if not
def writAsSum(num):
    for i in range (1, int(num / 2) + 1):
        if abundant(i) and abundant(num - i):
            return True
    return False

sum = 0
for i in range (28124):
    if not writAsSum(i):
        sum += i

print(sum)

#this program works but is very slow, taking around 1min 9secs. Hopefully I can make it more efficient at some point 