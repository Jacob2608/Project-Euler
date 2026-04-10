def pandigital(num_str):
    if len(num_str) != 9:
        return False

    return {"1", "2", "3", "4", "5", "6", "7", "8", "9"} == set(num_str)

def concat_multiples(n):
    concatenated = ""

    counter = 1
    while len(concatenated) < 9:
        concatenated += str(n * counter)
        counter += 1

    return concatenated

def main():
    largest_concat = 0
    # Upper bound has been set based on the fact that we must have at least two multiples concatenated
    for counter in range(100000):
        concatenated_multiples = concat_multiples(counter)

        if pandigital(concatenated_multiples) and int(concatenated_multiples) > largest_concat:
            largest_concat = int(concatenated_multiples)

    print(largest_concat)

if __name__ == "__main__":
    main()

# 932718654
