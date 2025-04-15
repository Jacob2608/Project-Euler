def reciprocal(num):
    '''
    Takes a positive integer and returns its reciprocal and the length of the recurring cycle in that reciprocal.

    Parameters:
    num (int): The number to find the reciprocal of, must be positive and greater than 1.

    Returns:
    (tuple) 
        (str) The reciprocal of the number, including brackets to indicate reciprocal cycles, where appropriate.
        (int) The length of the reciprocal cycle.
    '''
    remainder = 1 # The initial remainder (from 1 / num)
    recip = "0." 
    seen_remainders = [0] # So the below while loop stops when a remainder of 0 is found, prevents trailing 0s

    while remainder not in seen_remainders:
        recip += str(10 * remainder // num)
        seen_remainders.append(remainder)
        remainder = 10 * remainder - num * (10 * remainder // num)
    
    if remainder == 0:
        return recip, 0
    else: 
        index = 0
        while seen_remainders[index] != remainder:
            index += 1

        return recip[:index + 1] + "(" + recip[index + 1:] + ")", len(recip[index + 1:])

def main():
    max_num = 1
    max_cycle = ("1", 0)
    for i in range (2, 1000):
        reciprocal_cycle = reciprocal(i)

        if reciprocal_cycle[1] > max_cycle[1]:
            max_num = i
            max_cycle = reciprocal_cycle

    print(f"{max_num}:\nReciprocal = {max_cycle[0]}\nCycle Length = {max_cycle[1]}")

if __name__ == "__main__":
    main()
