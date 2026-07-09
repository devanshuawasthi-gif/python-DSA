# ---------------- HASHING USING DICTIONARY ----------------

# Create an empty hash table
employees = {}

# ------------------------------------------------
# INSERT (Add Key-Value Pair)      O(1)
# ------------------------------------------------
employees["EMP101"] = "Rahul"
employees["EMP102"] = "Priya"
employees["EMP103"] = "Amit"

print("After Insertion:")
print(employees)

# ------------------------------------------------
# ACCESS VALUE      O(1)
# ------------------------------------------------
print("\nEmployee EMP102:", employees["EMP102"])

# ------------------------------------------------
# SEARCH KEY      O(1)
# ------------------------------------------------
print("\nIs EMP101 Present?", "EMP101" in employees)

# ------------------------------------------------
# UPDATE VALUE      O(1)
# ------------------------------------------------
employees["EMP102"] = "Priya Sharma"

print("\nAfter Updating:")
print(employees)

# ------------------------------------------------
# DELETE BY KEY      O(1)
# ------------------------------------------------
del employees["EMP103"]

print("\nAfter Deletion:")
print(employees)

# ------------------------------------------------
# SIZE OF HASH TABLE      O(1)
# ------------------------------------------------
print("\nSize:", len(employees))

# ------------------------------------------------
# TRAVERSE KEYS
# ------------------------------------------------
print("\nKeys:")
for key in employees:
    print(key)

# ------------------------------------------------
# TRAVERSE VALUES
# ------------------------------------------------
print("\nValues:")
for value in employees.values():
    print(value)

# ------------------------------------------------
# TRAVERSE KEY-VALUE PAIRS
# ------------------------------------------------
print("\nKey-Value Pairs:")
for key, value in employees.items():
    print(key, ":", value)

# ------------------------------------------------
# GET VALUE SAFELY
# ------------------------------------------------
print("\nUsing get():")
print(employees.get("EMP101"))
print(employees.get("EMP999", "Not Found"))

# ------------------------------------------------
# CLEAR HASH TABLE
# ------------------------------------------------
employees.clear()

print("\nAfter Clear:")
print(employees)