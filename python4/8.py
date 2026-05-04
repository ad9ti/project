'''Take two sets and apply various set operations on them :
S1 = {Red ,yellow, orange , blue }
S2 = {violet, blue , purple}'''

S1 = {"Red", "yellow", "orange", "blue"}
S2 = {"violet", "blue", "purple"}

print("S1:", S1)
print("S2:", S2)

print("Union:", S1 | S2)
print("Intersection:", S1 & S2)
print("S1 - S2:", S1 - S2)
print("S2 - S1:", S2 - S1)
print("Symmetric Difference:", S1 ^ S2)
