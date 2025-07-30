def digit_cancel(frac):
    # frac should be a 1x2 array of integers

    for i in range(2):
        for j in range(2):
            if str(frac[0])[i] == str(frac[1])[j]:
                return (int(str(frac[0])[1-i]), int(str(frac[1])[1-j]))

def trivial(frac):
    # frac should be a 1x2 array of integers
    if str(frac[0])[1] == "0" and str(frac[1])[1] == "0":
        return True
    
    if frac[0] == frac[1]:
        return True
    
    return False

def find_product(fractions):
    numer = 1
    denom = 1

    for x in fractions:
        numer *= x[0]
        denom *= x[1]

    return (numer, denom)

def simplify(frac):
    numer = frac[0]
    denom = frac[1]

    counter = 2
    while counter <= numer:
        if numer % counter == 0 and denom % counter == 0:
            numer //= counter
            denom //= counter
            counter = 2

        counter += 1

    return (numer, denom)

digit_cancellable = []
def main():
    for denom in range(10, 100):
        for numer in range (10, denom):
            digit_cancelled = digit_cancel((numer, denom))

            if trivial((numer, denom)) or digit_cancelled == None or 0 in digit_cancelled:
                continue

            if numer / denom == digit_cancelled[0] / digit_cancelled[1]:
                digit_cancellable.append((numer, denom))

    product = find_product(digit_cancellable)

    print(simplify(product))

if __name__ == "__main__":
    main()

# Answer: 1 / 100 => 100
