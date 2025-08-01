def evaluate(word):
    value = 0
    word = word[1:-1]
    for x in word:
        value += ord(x) - 64
    return value

def triangle_inverse(tn):
    # The nth triangle number, tn = 0.5n(n + 1)
    # This uses the solution to the rearrangement of that, using the quadratic formula
    return -0.5 + (0.25 + 2*tn)**0.5

def main():
    with open("042 - Coded Triangle Numbers/words.txt") as f:
        words = f.read().split(",")

    num_triangle_words = 0
    for x in words:
        if triangle_inverse(evaluate(x)) % 1 == 0:
            num_triangle_words += 1

    print(num_triangle_words)

if __name__ == "__main__":
    main()
