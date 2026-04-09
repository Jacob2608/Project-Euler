class Fraction:
    def __init__(self, num, den):
        self.num = num
        self.den = den

    def add(self, frac2):
        if self.num == 0:
            return frac2
        elif frac2.num == 0:
            return self
        elif self.den == 0 or frac2.den == 0:
            return None

        sum_num = self.num * frac2.den + frac2.num * self.den
        sum_den = self.den * frac2.den

        return Fraction(sum_num, sum_den)

    def simplify(self):
        factor = 2

        while factor < int(self.num / 2) + 1 and factor < int(self.den / 2) + 1:
            if self.num % factor == 0 and self.den % factor == 0:
                self.num = int(self.num / factor)
                self.den = int(self.den / factor)

                factor = 2
            else:
                factor += 1
    
    def reciprocal(self):
        return Fraction(self.den, self.num)
    
    def __str__(self):
        return f"{self.num}/{self.den}"

def convergent_list(n):
    con_list = [2, 1]

    for counter in range(n - 1):
        if counter % 3 == 0:
            con_list.append(int(2 * (1 + counter / 3)))
        else:
            con_list.append(1)

    return con_list

def main():
    # e = [2; 1, 2, 1, 1, 4, 1, 1, 6, 1, ..., 1, 2k, 1, ...]
    convergent_of_e = 100
    con_list = convergent_list(convergent_of_e - 1)

    e_approx = Fraction(0, 0)
    for number in con_list[::-1]:
        e_approx = Fraction(number, 1).add(e_approx.reciprocal())

    e_approx.simplify # Probably unnecessary as I think the fraction will always come out in its simplest form

    print(e_approx)
    print(sum(map(int, (list(str(e_approx.num)))))) # A bit unnecessary to do it on one line but ah well

if __name__ == "__main__":
    main()

# 272
