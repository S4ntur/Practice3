n = int(input())
data = [int(x) for x in input().split()]
q = int(input())

for _ in range(q):
    command = input().split()
    operation = command[0]

    if operation == "add":
        x = int(command[1])
        data = [val + x for val in data]

    elif operation == "multiply":
        x = int(command[1])
        data = [val * x for val in data]

    elif operation == "power":
        x = int(command[1])
        data = [val ** x for val in data]

    elif operation == "abs":
        data = [abs(val) for val in data]

print(*data)