def total_digits(n):
    # returns the total amount of digits in the concatenation of all the natural numbers with number of digits less than or equal to n
    # e.g:
    #   n = 1 returns 9
    #   n = 2 returns 189

    sum = 0
    for i in range(1, n + 1):
        sum += i * (10**(i) - 10**(i - 1))
    return sum

def find_digit(n):
    num_digits = 1
    while total_digits(num_digits) < n:
        num_digits += 1

    x = n - total_digits(num_digits - 1)
    x -= 1
    x = x / num_digits

    number = str(int(10**(num_digits - 1) + x // 1))
    digit = number[int(x % 1 * num_digits)]
    
    return int(digit)

product = 1
product *= find_digit(1)
product *= find_digit(10)
product *= find_digit(100)
product *= find_digit(1000)
product *= find_digit(10000)
product *= find_digit(100000)
product *= find_digit(1000000)

print(product)
# 210
