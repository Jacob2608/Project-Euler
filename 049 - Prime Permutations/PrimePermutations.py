def prime (num):
    if num == 1:
        return False
    
    for i in range (2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

#a function to take a 4-digit number and return an array full of all its permutations greater than it
def permute (numInt):
    #change the number into a sorted array
    numList = []
    for x in str(numInt):
        numList.append(int(x)) 
    numList.sort()

    #iterate through all permutations and add them to an array if they are greater than the argument
    permutations = []
    current = ""
    for i in range (4): #skips any duplicate indices as permutations cannot use the same index more than once
        for j in range (4):
            if j == i:
                continue
            for k in range (4):
                if k == i or k == j:
                    continue
                for l in range (4):
                    if l == i or l == j or l == k:
                        continue
                    current = int(str(numList[i]) + str(numList[j]) + str(numList[k]) + str(numList[l]))
                    if current > numInt:
                        permutations.append(current)
    return permutations

for i in range (1001, 10000, 2): #only check odd numbers for efficiency
    if i == 1487: #this was given in the example so must be skipped
        continue
    if prime(i):
        permutations = permute(i)
        for x in permutations:
            if prime(x) and prime(2 * x - i) and 2 * x - i in permutations: #2 * x - i is the third element in the arithmentic sequence
                print(str(i) + str(x) + str(2 * x - i))
                break
