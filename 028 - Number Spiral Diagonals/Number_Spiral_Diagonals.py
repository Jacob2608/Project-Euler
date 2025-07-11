def main():
    x = 1001
    diagonal_sum = 1

    for i in range(3, x + 1, 2):
        diagonal_sum += 4*i**2 - 6*i + 6

    print(diagonal_sum)

if __name__ == "__main__":
    main()

# I like this problem a lot
# When writing out the 5x5 spiral and diagonal sum, you can see that the after the starting 1, the numbers come in pairs of 4
# Taking n to be the side length of each square (starting from the middle and working our way out):
#   - The first of a set of 4 is the area of the circle smaller, plus 1 less that the side length, i.e. (n-2)^2 + (n - 1)
#   - Each subsequent corner is (n - 1) greater than the previous
# Thus each pair of four has the sum: a + (a + n - 1) + (a + 2(n - 1)) + (a + 3(n - 1)),  where a = (n-2)^2 + (n - 1)
# This simplifies to 4n^2 - 6n + 6, as in the for loop