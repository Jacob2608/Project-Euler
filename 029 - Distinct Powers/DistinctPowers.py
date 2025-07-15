def main():
    distinct_combinations = set({})

    for a in range(2, 101):
        for b in range(2, 101):
            distinct_combinations.add(a**b)

    print(len(distinct_combinations))

if __name__ == "__main__":
    main()
