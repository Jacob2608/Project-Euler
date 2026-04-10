def prime (num):
    if num == 0 or num == 1:
        return False
    
    for i in range (2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

def factorial(n):
    if n < 0 or n % 1 != 0:
        return None
    
    product = 1
    for i in range(1, n + 1):
        product *= i

    return product

def permutation(digit_list, permutation_index):
    # permutation_index of 0 means the smallest permutation, 1 means the second smallest etc. 
    digit_list_copy = digit_list[:]
    num_digits = len(digit_list)

    if permutation_index % 1 != 0 or permutation_index < 0 or permutation_index >= factorial(num_digits):
        return None
    
    permuted_digits = []
    for counter in range(num_digits - 1):
        index = int(permutation_index / factorial(len(digit_list_copy) - 1))

        permuted_digits.append(digit_list_copy[index])

        permutation_index %= factorial(len(digit_list_copy) - 1)

        digit_list_copy.pop(index)

    permuted_digits.append(digit_list_copy[0])

    return permuted_digits

def main():
    largest_pandigital_prime = 0
    
    for num_digits in range(1, 10):
        digit_list = [x for x in range(1, num_digits + 1)]

        for permutation_index in range(factorial(num_digits)):
            this_permutation = int("".join(map(str, permutation(digit_list, permutation_index))))

            if prime(this_permutation) and this_permutation > largest_pandigital_prime:
                largest_pandigital_prime = this_permutation

    print(largest_pandigital_prime)

if __name__ == "__main__":
    main()

# 7652413
