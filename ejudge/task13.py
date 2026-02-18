input_strings = input().split()
numbers = [int(s) for s in input_strings]
primes = list(filter(
    lambda n: n > 1 and all(n % i != 0 for i in range(2, int(n**0.5) + 1)), 
    numbers
))

if primes:
    print(*primes)
else:
    print("No primes")