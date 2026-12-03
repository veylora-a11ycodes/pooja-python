#date: 3-12-2026

#dictionary method 

marks = {
    "Math": 95,
    "Computer": 96,
    "English": 98
}
#1. .keys() — To get all Keys
marks = {"Math": 95, "Computer": 96, "English": 98}
print(marks.keys())

#2. .values() — To get all Values (and Total/Percentage)
marks = {"Math": 95, "Computer": 96, "English": 98}
print(marks.values())
total = sum(marks.values())
print("Total:", total)
print("Percentage:", total * 100 / 300)

#3. .items() — To get both Keys and Values together
marks = {"Math": 95, "Computer": 96, "English": 98}
print(marks.items())

#4. .get("key") — To safely fetch a Value without crashing
marks = {"Math": 95, "Computer": 96, "English": 98}
print(marks.get("Math"))
print(marks.get("Science"))

#5. .update() — To add new items or update existing ones
marks = {"Math": 95, "Computer": 96, "English": 98}
marks.update({"Science": 97, "Math": 99})
print(marks)

#6. .pop("key") — To delete a specific item
marks = {"Math": 95, "Computer": 96, "English": 98}
marks.pop("Computer")
print(marks)

#7. .clear() — To empty the entire dictionary
marks = {"Math": 95, "Computer": 96, "English": 98}
marks.clear()
print(marks)

#8. .popitem() — To remove the last inserted item
marks = {"Math": 95, "Computer": 96, "English": 98}
marks.popitem()
print(marks)

#9. .copy() — To create a duplicate copy of the dictionary
marks = {"Math": 95, "Computer": 96, "English": 98}
new_marks = marks.copy()
print(new_marks)

#10. .setdefault("key", default_value) — To fetch a key, or add it if missing
marks = {"Math": 95, "Computer": 96, "English": 98}
marks.setdefault("Math", 97)     # "Math" is already 95, so it stays 95
marks.setdefault("Science", 94)  # "Science" is missing, so it gets added
print(marks)

#11. dict.fromkeys(keys, value) — To create a new dictionary with a single default value
subjects = ("Math", "Computer", "English")
marks = dict.fromkeys(subjects, 0)
print(marks)


# Status: 11/11 Dictionary methods covered.
# Know something extra? Drop your knowledge below—let's level up together.