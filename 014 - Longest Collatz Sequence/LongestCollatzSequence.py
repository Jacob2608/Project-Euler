def CollatzLength(start):
    sequence = [start]

    i = 0
    while sequence[len(sequence) - 1] != 1:
        sequence.append(sequence[i] / 2) if sequence[i] % 2 == 0 else sequence.append(3 * sequence[i] + 1) 
        i += 1

    return len(sequence)

maxLength = 0
number = 0

for i in range (1, 1000001):
    if CollatzLength(i) > maxLength:
        maxLength = CollatzLength(i)
        number = i

print(number)

