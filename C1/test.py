import csv

with open("merged_movies_data_1920.csv", newline="") as file:
    movies = list(csv.DictReader(file))

query = input("Enter a query (example: listing_rank > 50): ")
column, sign, value = query.split()

for movie in movies:
    actual = movie[column]
    query_value = value
    if actual.isdigit() and query_value.isdigit():
        actual, query_value = int(actual), int(query_value)

    if (sign == ">" and actual > query_value) or \
       (sign == "<" and actual < query_value) or \
       (sign == "==" and actual == query_value):
        print(movie)
