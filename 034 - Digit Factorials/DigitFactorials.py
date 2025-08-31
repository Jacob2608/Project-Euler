import math

digit_factorials = []

for i in range(10):
    digit_factorials.append(math.factorial(i))

def sum_digit_factorial(num):
    sum = 0
    for x in str(num):
        sum += digit_factorials[int(x)]

    return sum

count = 3
while(True):
    if count == sum_digit_factorial(count):
        print(count)

    count += 1

# 145
# 40585
# It found these 2 very quickly and then found nothing else, so I just assumed these were the only 2, which was true
# A better way to do this would be to find some way to establish a maximum possible value and check all those below it
