## this one actually kinda hard

def check_sum(my_coins):
    return my_coins[0] + 2*my_coins[1] + 5*my_coins[2] + 10*my_coins[3] + 20*my_coins[4] + 50*my_coins[5] + 100*my_coins[6] + 200*my_coins[7]

def increment_coins(my_coins, coin_list):
    for index, num_coins in enumerate(my_coins):
        if num_coins < 200 / coin_list[index]:
            new_my_coins = []
            new_my_coins.extend(list(map(int, list("0"*len(my_coins[:index])))))
            new_my_coins.append(num_coins + 1)
            
            if index + 1 < len(my_coins):
                new_my_coins.extend(my_coins[index + 1:])
            
            return new_my_coins

    return None

def skip_combinations(my_coins, coin_list):
    for index, num_coins in enumerate(my_coins)[::-1]:
        if num_coins != 0:
            new_my_coins = []
            new_my_coins.extend(list(map(int, list("0"*len(my_coins[:index])))))

            if num_coins < 200 / coin_list[index]:
                new_my_coins.append(num_coins + 1)
                if index + 1 < len(my_coins):
                    new_my_coins.extend(list(map(int, list("0"*len(my_coins[index + 1:])))))
            else:
                new_my_coins.append(0)
                new_my_coins.append(my_)



def main():

    print("running")
    coin_list = [1, 2, 5, 10, 20, 50, 100, 200]

    my_coins = [0, 0, 0, 0, 0, 0, 0, 0]
    valid_combinations = 0

    while not(my_coins is None):
        if check_sum(my_coins) == 200:
            valid_combinations += 1

        my_coins = increment_coins(my_coins, coin_list)

    print(valid_combinations)

if __name__ == "__main__":
    main()
