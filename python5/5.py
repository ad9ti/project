'''Store details of n movies in a dictionary by taking input from the user. Each movie must store details like name, year, director name, production cost, collection made (earning) & perform the following :-
a) print all movie details

b) display name of movies released before 2015

c) print movies that made a profit.

d) print movies directed by a particular director.'''

movie = {}
n = int(input("Enter no of movies"))

for i in range(n):
    name= input("movie name: ")
    year = int(input("year: "))
    director = input("director name: ")
    Cost = int(input("production cost: "))
    profit = int(input("profit : "))
    movie[name] = [ year, director, Cost, profit]
    
for key,value in movie.items():
    print(f"name:{key}, details:{value}")

for key,value in movie.items():
    if value[0] < 2015:
        print(f"Relased before 2015:{key}")

for key,value in movie.items():
    if value[3] > 0:
        print(f"Movies that made profit:{key}")

director_name = input("Enter director name to filter movies: ")
for key, value in movie.items():
    if value[1] == director_name():
        print(key)