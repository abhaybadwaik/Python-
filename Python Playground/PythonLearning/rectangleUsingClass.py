class Rectangle:
    def __init__(self):
        self.len=0
        self.bred=0
    def area(self):
        print(self.len * self.bred)
    def perimeter(self):
        print( 2 *(self.len + self.bred))
r=Rectangle()
r.len=int(input())
r.bred=int(input())
r.area()
r.perimeter()