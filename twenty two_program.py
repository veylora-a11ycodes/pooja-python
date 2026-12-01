#date: 1-12-2026

# ====================================
# Project: My Favorite Movies List 😁
# ====================================

# 1. Create a list of movies
movies = ["3 Idiots", "Dangal", "colony", "hanuman ansh"]

# 2. Add a new movie to the list
movies.append("20th century girl")

# 3. Sort the list alphabetically (A to Z)
movies.sort()

# 4. Print the list with numbers
print("--- My Favorite Movies ---")
for number, movie in enumerate(movies, start=1):
    print(f"{number}. {movie}")

# 5. Print the total number of movies
print("\nTotal Movies:", len(movies))


