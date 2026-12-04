#date: 4-12-2026

# ==========================================
# ALL 17 PYTHON SET METHODS 
# ==========================================

# Create a starting set
s = {10, 20, 30}
print("Starting Set:", s)


# ------------------------------------------
# 1. ADDING AND COPYING ITEMS
# ------------------------------------------

# add(): Adds one new item to the set
s.add(40)
print("After add(40):", s)

# update(): Adds multiple items (from a list, tuple, or set) at once
s.update([50, 60])
print("After update([50, 60]):", s)

# copy(): Creates a separate duplicate copy of the set
s_copy = s.copy()
print("Copied set:", s_copy)


# ------------------------------------------
# 2. REMOVING (DELETING) ITEMS
# ------------------------------------------

# remove(): Deletes a specific item (gives an ERROR if the item is missing)
s.remove(60)
print("After remove(60):", s)

# discard(): Deletes a specific item (does NOT give an error if the item is missing)
s.discard(999)  # 999 is not in the set, so nothing happens and no error
print("After discard(999):", s)

# pop(): Removes and returns one random item from the set
removed_item = s.pop()
print("pop() removed:", removed_item, "| Remaining set:", s)

# clear(): Deletes all items and makes the set empty
s_copy.clear()
print("After clear():", s_copy)  # Output: set()


# ------------------------------------------
# 3. MATH OPERATIONS (RETURNS A NEW SET)
# ------------------------------------------

A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

# union(): Combines all unique items from both sets
print("union():", A.union(B))  # {1, 2, 3, 4, 5, 6}

# intersection(): Keeps only the common items found in both sets
print("intersection():", A.intersection(B))  # {3, 4}

# difference(): Keeps items that are in A, but NOT in B
print("difference(A - B):", A.difference(B))  # {1, 2}

# symmetric_difference(): Keeps items from both sets, EXCEPT the common ones
print("symmetric_difference():", A.symmetric_difference(B))  # {1, 2, 5, 6}


# ------------------------------------------
# 4. UPDATE METHODS (CHANGES ORIGINAL SET)
# ------------------------------------------

# intersection_update(): Updates A to keep only common items
A1 = {1, 2, 3, 4}
A1.intersection_update(B)
print("After intersection_update():", A1)  # {3, 4}

# difference_update(): Updates A by removing items that are also in B
A2 = {1, 2, 3, 4}
A2.difference_update(B)
print("After difference_update():", A2)  # {1, 2}

# symmetric_difference_update(): Updates A to keep only non-common items
A3 = {1, 2, 3, 4}
A3.symmetric_difference_update(B)
print("After symmetric_difference_update():", A3)  # {1, 2, 5, 6}


# ------------------------------------------
# 5. CHECKING METHODS (RETURNS TRUE OR FALSE)
# ------------------------------------------

small = {1, 2}
big = {1, 2, 3, 4}
different = {8, 9}

# issubset(): Checks if all items of 'small' are inside 'big'
print("issubset():", small.issubset(big))  # True

# issuperset(): Checks if 'big' contains all items of 'small'
print("issuperset():", big.issuperset(small))  # True

# isdisjoint(): Checks if two sets have NO items in common
print("isdisjoint():", small.isdisjoint(different))  # True


# Mission Complete! All Python Set methods end right here.
# Btw, if you have any other useful examples, please let me know!😁
