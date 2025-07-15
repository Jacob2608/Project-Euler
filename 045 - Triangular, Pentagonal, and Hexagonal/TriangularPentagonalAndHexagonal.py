def triangular_inverse(T):
    # The nth triangular number, Tn = n(n + 1) / 2
    # This is the rearrangement of that into a quadratic equation, solved using the quadratic formula
    return (-1 + (1 + 8*T)**0.5) / 2

def pentagonal_inverse(P):
    # The nth pentagonal number, Pn = n(3n - 1) / 2
    # This is the rearrangement of that into a quadratic equation, solved using the quadratic formula
    return (1 + (1 + 24*P)**0.5) / 6

def hexagonal(n):
    # The nth triangular number, Hn = n(2n - 1)
    return n * (2*n - 1)

def main():
    n = 144
    while True:
        hexagonal_num = hexagonal(n)

        if triangular_inverse(hexagonal_num) % 1 == 0 and pentagonal_inverse(hexagonal_num) % 1 == 0:
            print(hexagonal_num)
            break

        n += 1

if __name__ == "__main__":
    main()

# 1533776805
