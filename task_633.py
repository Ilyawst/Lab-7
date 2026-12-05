def squares(n):
    result = []
    for n in range(1, n + 1):
        result.append(n * n)
    print(tuple(result))


n = int(input('Enter number: '))
squares(n)
