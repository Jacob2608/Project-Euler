def integer_side_combis(p):
    combinations = 0
    for a in range(1, p // 3 + 1):
        for b in range(a, (p - a) // 2 + 1):
            c = p - a - b
            if a**2 + b**2 == c**2:
                combinations += 1

    return combinations

def main():
    largest = 0
    max_p = 0

    for i in range(3, 1001):
        current = integer_side_combis(i)
        if current > largest:
            largest = current
            max_p = i

    print(max_p)

if __name__ == "__main__":
    main()

# 840
# Kinda slow though
