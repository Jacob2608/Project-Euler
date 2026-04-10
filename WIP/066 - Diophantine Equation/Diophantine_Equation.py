# https://en.wikipedia.org/wiki/Pell%27s_equation
# https://math.stackexchange.com/questions/265690/continued-fraction-of-a-square-root

# current issue is to do with floating point precision
# would be better to do in exact form - library or custom functions?

def continued_fraction_sqrt(n):
    number_list = [n ** 0.5]
    floored_list = [int(n ** 0.5)]

    counter = 0
    while number_list[counter] not in number_list[:-1]:
        print(number_list)
        number_list.append(1 / (number_list[counter] - floored_list[counter]))
        floored_list.append(int(number_list[counter + 1]))

        counter += 1

        if counter == 10:
            return

    return floored_list

def minimal_solution_in_x(D):
    # Diophantine Equation: x^2 - D*y^2 = 1
    if D**0.5 % 1 == 0:
        return -1

    y = 1
    while True:
        x = (1 + D*y**2)**0.5

        if x % 1 == 0:
            return x
        
        y += 1

    '''
    x = 2
        while True:
            y = ((x**2 - 1) / D)**0.5

            if y % 1 == 0:
                return x
            
            x += 1
    '''

def main():
    max_D = 1000

    max_x_found = -1
    for D in range(2, max_D + 1):
        ##
        #print(D)
        ##
        this_minimal_x = minimal_solution_in_x(D)
        if this_minimal_x > max_x_found:
            max_x_found = this_minimal_x
            print(max_x_found)

    print(max_x_found) 

def test():
    print(continued_fraction_sqrt(5))

if __name__ == "__main__":
    test()
