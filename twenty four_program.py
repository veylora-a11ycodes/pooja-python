#date: 3-12-2026

#python dictionary
marks={
    "pooja":98,
    "ella":97,
    "veylore":95,
}
print(marks,type(marks))

# properties of python dictionaries
#1: it is unodered.
#2: it is mutable.
#3: it is indexed.
#4: cannot contain dublicate keys.


#1. Unordered (Items do not rely on a fixed numeric position; in older Python versions, the insertion order wasn't guaranteed)

d = {"a": 1, "b": 2, "c": 3}
print(d)

#2. Mutable (Values can be changed, added, or removed after creation)

d = {"Math": 80, "Hindi": 90}
d["Math"] = 95  # Changes 80 to 95
print(d)        # Output: {'Math': 95, 'Hindi': 90}

#3. indexed (Instead of 0, 1, 2, dictionaries are indexed using keys to access values)

d = {"name": "Aman", "age": 20}
print(d["name"])  # Output: Aman

#4. Cannot contain duplicate keys (Writing the same key twice overwrites the old value)

d = {"Math": 80, "Math": 99}
print(d)  # Output: {'Math': 99}
