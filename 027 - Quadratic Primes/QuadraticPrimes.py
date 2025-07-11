import math

def prime(n):
    if n in (0, 1) or n < 0: return False

    for i in range(2, math.ceil((n + 1)**0.5)):
        if n % i == 0:
            return False
    return True

def check_quadratic(a, b):
    counter = 0
    while True:
        value = counter**2 + a*counter + b
        
        if prime(value):
            counter += 1
        else:
            return (a*b, counter - 1)
        
def main():
    best_function = (0, 0)
    for a in range(-999, 1000):
        
        # As the quadratic must produce a prime number for n = 0, b must be prime
        # Therefore, we can ignore negative and even values of b
        # Thus, we can start with b = 3, and iterate with a step of 2
        # While 2 is prime, the best quadratic is not with b = 2, so I have written the loop like this for simplicity
        for b in range(3, 1001, 2):
            if not prime(b): continue

            current_function = check_quadratic(a, b)
            if current_function[1] > best_function[1]:
                best_function = current_function

    print(best_function)

if __name__ == "__main__":
    main()
