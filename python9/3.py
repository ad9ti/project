# 3. Create programs to implement different types of inheritances.
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} makes a sound."
    
    def Common(self):
        return f"{self.name} is an animal."

class Dog(Animal):
    def speak(self):
        return f"{self.name} : Woof"

class Mammal(Animal):
    def Type(self):
        return f"{self.name} is a mammal"
    
class Cow(Mammal):
    def speak(self):
        return f"{self.name} : Mooo"

class Herbivore(Animal):           
    def diet(self):
        return f"{self.name} eats only plants."

class Carnivore(Animal):                    
    def diet(self):
        return f"{self.name} eats only meat."

class Omnivore(Animal):                     
    def diet(self):
        return f"{self.name} eats plants and meat."

class Land:
    def walk(self):
        return f"{self.name} walks on land."

class Water:
    def swim(self):
        return f"{self.name} swims in water."

class Amphibian(Land, Water, Animal):   
    def __init__(self, name):
        self.name = name

    def describe(self):
        return f"{self.name} can survive on land and in water."

print("SINGLE INHERITANCE")
d = Dog("dog")
print(d.speak())  
print(d.Common())
print()

print("MULTILEVEL INHERITANCE")
c = Cow("cow") 
print(c.speak())  
print(c.Type())
print(c.Common())
print()

print("HIERARCHICAL INHERITANCE")
de= Herbivore("deer")
t= Carnivore("tiger")
a = Omnivore("ant")
for animal in [de, t, a]:
    print(animal.diet()) 
    print(animal.Common())
    print()

print("MULTIPLE INHERITANCE")
f= Amphibian("frog") 
print(f.walk())    
print(f.swim())      
print(f.describe())
print(f.Common())  