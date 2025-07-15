truncatable = []

def prime (num):
    if num == 1:
        return False
    
    for i in range (2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

def check_truncatability(n):
    '''
        Checks the truncatability from the rear and front.
    '''
    if not prime(n):
        return False
    
    # Rear
    for i in range(1, len(str(n))):
        if not prime(int(str(n)[:-i])):
            return False
        
    # Front
    for i in range(1, len(str(n))):
        if not prime(int(str(n)[i:])):
            return False
        
    return True

def main_alg(num_digits):
    '''
        I couldn't think of a better name.

        This systematically generates the list of all numbers with num_digits digits to check if they are truncatable primes.
        A very simple way to do this would just be to start at 10**(num_digits - 1) and iterate up to 10**(num_digits), but this is inefficient.
        We can use the following criteria to reduce the number of possibilities that we need to check:
            - The first digit must be one of (2, 3, 5, 7), because when truncating from the right we will be left with this so it must be prime.
            - All digits in the middle must be one of (1, 3, 7, 9), because when truncating from the right the number will at some point end in this digit, and no prime number ends in an even number or 5.
            - The last digit can only be one of (3, 7), as when truncating from the left we will end up with this, so it must be prime, and when starting out this will be the rightmost digit, and no prime ends in 2 or 5.
    '''
    # Outer loop for the starting digits
    for x in (2, 3, 5, 7):
        # Inner loop for the rest of the digits
        for i in range(4**(num_digits - 2)): # -1 because the left digit is already assigned, -1 again because the rightmost digit is assigned in the loop with y
            current_num = x * 10**(num_digits - 1)

            # Loop to assign all the middle digits
            for j in range(num_digits - 2):
                current_num += (1, 3, 7, 9)[(i % 4**(num_digits - 2 - j) // 4**(num_digits - j - 3))] * 10**(num_digits - j - 2)
                # I cannot be bothered to right a good explanation for this
                # Good luck
                # The term with the modulo deals with how many times the sequence for this digit occurs. As we progress through the digits, we do a modulo with a smaller number, so the sequence occurs more often
                # The term with the integer division controls how many times a digit repeats before moving onto the next one. As we progress through the digits, we do integer division with a larger number because each digit occurs fewer times before progressing
        
            # Checking the two possibilities of the rightmost digit
            for y in (3, 7):
                if check_truncatability(current_num + y):
                    truncatable.append(current_num + y)

def main():
    num_digits = 2
    while len(truncatable) < 11:
        main_alg(num_digits)
        num_digits += 1

    print(truncatable)
    print(sum(truncatable))

if __name__ == "__main__":
    main()

# [23, 37, 53, 73, 313, 317, 373, 797, 3137, 3797, 739397]
# 748317
