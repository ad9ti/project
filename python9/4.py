# 4. Create a class to implement method Overriding.
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):                          
        return f"{self.name} makes a sound."

    def Common(self):
        return f"{self.name} is an animal."

class Dog(Animal):
    def speak(self):                          
        return f"{self.name} says: Woof!"

class Cat(Animal):
    def speak(self):                          
        return f"{self.name} says: Meow!"

class Cow(Animal):
    def speak(self):                          
        return f"{self.name} says: Mooo!"
    
a = Dog("dog")
b = Cow("cow")
c = Cat("cat")
for animal in [a,b,c]:
    print(animal.speak())
    print(animal.Common())
    print()