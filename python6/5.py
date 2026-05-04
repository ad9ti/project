#Write a lambda function to find volume of cone.
conevol = lambda r, h: (1/3) * 3.14159 * (r**2) * h

radius = 3
height = 5

print("Volume of cone:", conevol(radius, height))