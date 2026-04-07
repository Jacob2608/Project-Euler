def prime(num):
    if num == 1:
        return False
    
    for i in range (2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

def distinct_prime_factors(num):
    factors = set({})

    check_factor = 2
    while not prime(num):
        if num % check_factor == 0 and prime(check_factor):
            factors.add(check_factor)
            num = int(num / check_factor)
            check_factor = 1

        check_factor += 1

    factors.add(num)

    return factors

def main():
    num_distinct_prime_factors = 4
    consecutive_num_count = 4

    valid_numbers = []

    num = 2
    while True:
        if len(distinct_prime_factors(num)) == num_distinct_prime_factors:
            valid_numbers.append(num)

            if len(valid_numbers) == consecutive_num_count:
                print(valid_numbers[0])
                break
        else:
            valid_numbers = []

        num += 1

if __name__ == "__main__":
    main()

# 134043
# This was very inefficient and took about 3 minutes
