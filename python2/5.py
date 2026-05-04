#Check whether the quadratic equation has real roots or imaginary roots. Display the roots.
a = 1
b = 4
c = 5

d = b**2 - 4*a*c
if d > 0:
    root1 = (-b + (d)**(1/2)) / (2*a)
    root2 = (-b - (d)**(1/2)) / (2*a)
    print('Real and distinct roots:', root1, root2)
elif d == 0:
    root = -b / (2*a)
    print('Real and equal roots:', root)
else:
    real_part = -b / (2*a)
    imag_part = (-d)**(1/2) / (2*a)
    print('Imaginary roots:', f'{real_part} + {imag_part}i', f'{real_part} + {imag_part}i')