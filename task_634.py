def square(n):
    """Return the square value of the input number.
    The input number must be integer."""
    return n ** 2


number = int(input('Enter number: '))
print(square(number))
print(square.__doc__)
