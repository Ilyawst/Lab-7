def sum_numbers():
    n = int(input('Enter number: '))
    if n == 0:
        return 0
    return n + sum_numbers()
print(sum_numbers())
