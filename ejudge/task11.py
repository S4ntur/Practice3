class Pair:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def add(self, other_pair):
        return Pair(self.a + other_pair.a, self.b + other_pair.b)

data = input().split()
    
a1 = int(data[0])
b1 = int(data[1])
a2 = int(data[2])
b2 = int(data[3])

p1 = Pair(a1, b1)
p2 = Pair(a2, b2)

result = p1.add(p2)
print(f"Result: {result.a} {result.b}")