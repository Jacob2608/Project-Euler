def factorial(num):
    factorial = 1
    for i in range(1, num + 1):
        factorial *= i
    return factorial

numbers = [0, 1, 2, 3, 4 , 5, 6, 7, 8, 9] 
permutationCode = 1000000 #which permutation we want, ie 10 means the 10th smallest
permutation = ""

for i in range(len(numbers)):
    #this factorial is used twice, the variable means we call the function half as many times
    fact = factorial(len(numbers) - 1) 

    #get the index
    placeholderIndex = permutationCode / fact
    if placeholderIndex % 1 == 0:
        index = int(placeholderIndex - 1)
    else: 
        index = int(placeholderIndex)
    
    #add our number and set up for next cycle
    permutation += str(numbers[index])
    permutationCode -= fact * index
    numbers.pop(index)

print(permutation)
