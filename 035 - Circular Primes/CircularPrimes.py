def prime (num):
    if num == 1:
        return False
    
    for i in range (2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

def rotate(x):
    return int(str(x)[1:] + str(x)[0])

def check_rots(x):
    if not prime(x):
        return False
    
    for i in range(len(str(x)) - 1):
        x = rotate(x)
        if not prime(x):
            return False
        
    return True

def main():
    counter = 0

    for i in range(1, 1000000):
        if '0' in str(i):
            continue        

        if check_rots(i):
            counter += 1

    print(counter)

if __name__ == "__main__":
    main()

# 55

# There is definitely room to make this more efficient, but I cannot be bothered at the moment
# We know that each digit can only be one from the list: 1, 3, 7, 9 except when dealing with some 1-digit exceptions (2 and 5)
# Therefore we can generate a much smaller list of numbers that we would need to check (~12500 instead of 1000000 I think)
# This could be done in a way similar to my solution to problem 37, however as I said I cannot be bothered.
