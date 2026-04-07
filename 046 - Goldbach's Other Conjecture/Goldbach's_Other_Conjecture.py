def prime(num):
    if num == 1:
        return False
    
    for i in range (2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

def composite(num):
    if num == 1:
        return False
    
    return not(prime(num))

def goldbach_conjecture(num):
    for square in range(1, int((0.5 * num)**0.5) + 1):
        prime_num = num - 2 * (square ** 2)

        if prime(prime_num):
            return True

    return False

def main():
    num = 1
    while True:
        if composite(num):
            if not goldbach_conjecture(num):
                print(num)
                break

        num += 2

if __name__ == "__main__":
    main()

# 5777