'''3.Assume a file city.txt with details of 5 cities in given format (cityname population(in lakhs) area(in sq KM) ):
Example:
Dehradun 5.78 308.20
Delhi 190 1484
……………
Open file city.txt and read to:
a.	Display details of all cities
b.	Display city names with population more than 10Lakhs
c.	Display sum of areas of all cities'''

city_data = [
    "Dehradun 6 300",
    "New Delhi 8.1 1407",
    "Mumbai 20 600.9",
    "Chandigarh 5 111",
    "Shimla 2 100"
]
with open("city.txt", "w") as f:
    for line in city_data:
        f.write(line + "\n")


with open("city.txt", "r") as f:
    cities = f.readlines()

total_area = 0

print("All city details:")
for line in cities:
    data = line.strip().split()

    if data: 
        name = data
        population = float(data[1])
        area = float(data[2])

        print(name, population, area)

        total_area = total_area + area

for line in cities:
    data = line.strip().split()

    if data: 
        name = data[0]
        population = float(data[1])
        if population > 10:
            print("City with population > 10L :", name)

print("Total area of all cities:", total_area)