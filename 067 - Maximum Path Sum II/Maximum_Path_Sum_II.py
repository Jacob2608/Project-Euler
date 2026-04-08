def compress_triangle(triangle):
    if len(triangle) == 1:
        return triangle
    
    current_row = triangle[1]
    row_above = triangle[0]
    
    for index in range(len(current_row)):
        if index == 0:
            current_row[0] += row_above[0]
        elif index == len(current_row) - 1:
            current_row[index] += row_above[index - 1]
        else:
            current_row[index] += row_above[index] if row_above[index] > row_above[index - 1] else row_above[index - 1]

    triangle.pop(0)

    return triangle

def main():
    with open("067 - Maximum Path Sum II/triangle.txt") as f:
        triangle = f.read().split("\n")
        triangle = [list(map(int, x.split(" "))) for x in triangle]

    while len(triangle) != 1:
        triangle = compress_triangle(triangle)
    
    longest_path = 0
    for path in triangle[0]:
        if path > longest_path:
            longest_path = path

    print(longest_path)

if __name__ == "__main__":
    main()

# 7273