def isUsual(a):
    while a % 2 == 0:
        a//=2
    while a % 3 == 0:
        a//=3
    while a % 5 == 0:
        a//=5
    if a == 1:
        return True
    else:
        return False

x = int(input())
if isUsual(x):
    print("Yes")
else:
    print("No")