#5.	Create multiple suitable exceptions for a file handling program. 
try:
    filename = input("Enter filename to read: ")
    f = open(filename, "r")

    line = f.readline()
    number = int(line) 
    print("Number in file:", number)

    divisor = int(input("Enter divisor: "))
    result = number // divisor 
    print("Division result:", result)

except FileNotFoundError as e:
    print("Error: File not found!", e)

except ValueError as e:
    print("Error: Cannot convert to integer!", e)

except ZeroDivisionError as e:
    print("Error: Division by zero!", e)

except Exception as e:
    print("Some other error occurred:", e)

finally:
    try:
        f.close()
    except NameError:
        pass