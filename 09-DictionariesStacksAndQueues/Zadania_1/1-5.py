countries = [
    {"name" : "Poland ", "population" : 38000000},
    {"name" : "Germany", "population" : 84000000},
    {"name" : "France ", "population" : 67000000},
    {"name" : "USA    ", "population" : 349000000},
    {"name" : "Spain  ", "population" : 49000000}
]

print("COUNTRY       POPULATION")
for country in countries:
    print(f"{country['name']}       {country['population']}")
