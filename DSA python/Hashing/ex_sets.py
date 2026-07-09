# ---------------- SET OPERATIONS ----------------

# Create a Set
employees = {"Rahul", "Priya", "Amit"}

print("Original Set:")
print(employees)

# Add an Element
employees.add("Karan")
print("\nAfter Adding Karan:")
print(employees)

# Add Multiple Elements
employees.update(["Neha", "Rohan"])
print("\nAfter Adding Multiple Employees:")
print(employees)

# Search an Element
print("\nIs Rahul Present?", "Rahul" in employees)

# Remove an Element
employees.remove("Amit")
print("\nAfter Removing Amit:")
print(employees)

# Discard an Element
employees.discard("Dev")
print("\nAfter Discarding Dev:")
print(employees)

# Pop a Random Element
removed = employees.pop()
print("\nRemoved Employee:", removed)
print(employees)

# Size of Set
print("\nTotal Employees:", len(employees))

# Traverse the Set
print("\nEmployees:")
for employee in employees:
    print(employee)

# Copy the Set
copy_set = employees.copy()
print("\nCopied Set:")
print(copy_set)

# Another Set
team2 = {"Rahul", "Rohan", "Ankit", "Sohan"}

# Union
print("\nUnion:")
print(employees.union(team2))

# Intersection
print("\nIntersection:")
print(employees.intersection(team2))

# Difference
print("\nDifference:")
print(employees.difference(team2))

# Symmetric Difference
print("\nSymmetric Difference:")
print(employees.symmetric_difference(team2))

# Subset
print("\nSubset:")
print({"Rahul"}.issubset(employees))

# Superset
print("\nSuperset:")
print(employees.issuperset({"Rahul"}))

# Disjoint
print("\nDisjoint:")
print(employees.isdisjoint({"XYZ", "ABC"}))

# Clear the Set
employees.clear()
print("\nAfter Clear:")
print(employees)