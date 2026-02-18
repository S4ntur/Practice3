import math

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def show(self):
        print(f"({self.x}, {self.y})")

    def move(self, new_x, new_y):
        self.x = new_x
        self.y = new_y

    def dist(self, other_point):
        return math.sqrt((self.x - other_point.x)**2 + (self.y - other_point.y)**2)


line1 = input().split()
x1 = int(line1[0])
y1 = int(line1[1])
    
p1 = Point(x1, y1)
p1.show()

line2 = input().split()
new_x = int(line2[0])
new_y = int(line2[1])
    
p1.move(new_x, new_y)
p1.show()

line3 = input().split()
x2 = int(line3[0])
y2 = int(line3[1])
    
p2 = Point(x2, y2)

distance = p1.dist(p2)
print(f"{distance:.2f}")