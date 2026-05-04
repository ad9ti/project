r = 5  
i = 0

while i < r:
    
    j = 1
    while j <= r - i:
        print(j, end='')
        j += 1

    
    j = 0
    while j < i:
        print('*', end='')
        j += 1

    j = r - i
    while j > 0:
        print(j, end='')
        j -= 1

    print() 
    i += 1
