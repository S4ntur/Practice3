def valid(a):
    while a > 0:
        if (a%10)%2!=0:
            return False
        a = a//10
    return True

x = int(input())

if valid(x) == True:
    print("Valid")
else:
    print("Not valid")