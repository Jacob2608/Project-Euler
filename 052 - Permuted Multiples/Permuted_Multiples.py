def check_multiples(num):
    return sorted(list(str(num))) == (
        sorted(list(str(2 * num))) ) == (
        sorted(list(str(3 * num))) ) == (
        sorted(list(str(4 * num))) ) == (
        sorted(list(str(5 * num))) ) == (
        sorted(list(str(6 * num))) )

def main():
    num = 1
    while not check_multiples(num):
        num += 1

    print(num)

if __name__ == "__main__":
    main()

# 142857