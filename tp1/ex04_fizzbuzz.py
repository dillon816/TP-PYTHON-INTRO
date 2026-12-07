for n in range(1, 51):
    # on teste d'abord le cas 3 et 5, sinon il n'est jamais atteint
    if n % 3 == 0 and n % 5 == 0:
        print("FizzBuzz")
    elif n % 3 == 0:
        print("Fizz")
    elif n % 5 == 0:
        print("Buzz")
    else:
        print(n)
