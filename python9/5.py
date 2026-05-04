'''5. Create a class for operator overloading which adds two Point Objects where Point has x & y values
e.g. if
P1(x=10,y=20)
P2(x=12,y=15)
P3=P1+P2 => P3(x=22,y=35)
'''
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Point(self.x - other.x, self.y - other.y)
    
P1 = Point(x=80, y=70)
P2 = Point(x=20, y=30)
P3 = P1 + P2
P4 = P1 - P2
print("P1 : ", P1.x, P1.y)         
print("P2 : ", P2.x, P2.y)          
print("P1 + P2 : ", P3.x, P3.y)  
print("P1 - P2 : ", P4.x , P4.y) 

