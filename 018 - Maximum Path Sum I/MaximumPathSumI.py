#returns the binary form of the input integer, without the 0b at the start
def ToBinary(n):
    if n == 0: #this is so that, when the number is 0 the path doesn't have an extra L
        return ""

    binary = str(bin(n))
    output = ""
    for i in range (2, len(binary)):
        output += binary[i]
    return output

#reading file data and converting it into a 2d list
f = open("018 - Maximum Path Sum I/triangle.txt")
fileData = f.read().split("\n") #fileData will be a list of strings
f.close()

triangle = []
for x in fileData:
    triangle.append(x.split(" ")) #triangle will be a list of string lists

#finding the largest path sum
largestSum = 0
for i in range(2 ** (len(triangle) - 1)): #there are len(triangle - 1) decisions to make (L or R), so there are 2 ^ (that) paths
    path = ""
    path += "L" * (len(triangle) - 1 - len(ToBinary(i))) #if the binary number has fewer digits than decisions to make, we need leading Ls
    for x in ToBinary(i):
        if x == "0":
            path += "L"
        else:
            path += "R"

    sum = int(triangle[0][0]) #start value in the triangle
    xPos = 0
    for j in range(0, len(path)):
        #we descend down the triangle with each iteration
        if path[j] == "L":
            sum += int(triangle[j + 1][xPos])
        else:
            xPos += 1
            sum += int(triangle[j + 1][xPos])

    if sum > largestSum:
        largestSum = sum

print(largestSum)

#I wrote this in Python because I could not figure out how to get 2D lists to work in C#
#Hopefully when I look back at this I will know how to use lists in C#