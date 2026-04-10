# Quite an inefficient brute force solution - took about a minute to run
# This esssentially uses the solution to problem 024, but I didn't realise until afterwards so I re-wrote it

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

def find_pandigital_products(permuted_list, found_products):
    for x_index in range(1, len(permuted_list) - 4):
        for equal_index in range(x_index + 1, len(permuted_list) - 2):
            multiplicand = int("".join(map(str, permuted_list[:x_index])))
            multiplier = int("".join(map(str, permuted_list[x_index:equal_index])))
            product = int("".join(map(str, permuted_list[equal_index:])))
            
            if multiplicand * multiplier  == product:
                found_products.add(product)

    return found_products

def main():
    digit_list = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    found_products = set(())

    for permutation_index in range(factorial(len(digit_list))):
        permuted_list = permutation(digit_list, permutation_index)
        found_products = find_pandigital_products(permuted_list, found_products)

    print(found_products)
    print(sum(found_products))

if __name__ == "__main__":
    main()

# 45228
