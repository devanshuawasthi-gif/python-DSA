# ---------------- SET OPERATIONS ----------------

# Create a Set
students = {"Ravi", "Priya", "Amit"}

print("Original Set:")
print(students)

# ------------------------------------------------
# ADD ELEMENT -> add()      O(1)
# ------------------------------------------------
students.add("Karan")
print("\nAfter add('Karan'):")
print(students)

# ------------------------------------------------
# ADD MULTIPLE ELEMENTS -> update()      O(n)
# ------------------------------------------------
students.update(["Ankit", "Neha"])
print("\nAfter update():")
print(students)

# ------------------------------------------------
# SEARCH ELEMENT -> in      O(1)
# ------------------------------------------------
print("\nIs Ravi Present?", "Ravi" in students)
print("Is Mohan Present?", "Mohan" in students)

# ------------------------------------------------
# SIZE OF SET -> len()      O(1)
# ------------------------------------------------
print("\nSize of Set:", len(students))

# ------------------------------------------------
# REMOVE ELEMENT -> remove()      O(1)
# (Raises an error if element does not exist)
# ------------------------------------------------
students.remove("Amit")
print("\nAfter remove('Amit'):")
print(students)

# ------------------------------------------------
# DISCARD ELEMENT -> discard()      O(1)
# (Does NOT raise an error if element does not exist)
# ------------------------------------------------
students.discard("Rahul")
print("\nAfter discard('Rahul'):")
print(students)

# ------------------------------------------------
# POP ELEMENT -> pop()      O(1)
# (Removes a random element)
# ------------------------------------------------
removed = students.pop()
print("\nRemoved Element:", removed)
print(students)

# ------------------------------------------------
# TRAVERSE SET      O(n)
# ------------------------------------------------
print("\nTraversing Set:")
for student in students:
    print(student)

# ------------------------------------------------
# COPY SET      O(n)
# ------------------------------------------------
copy_set = students.copy()
print("\nCopied Set:")
print(copy_set)

# ------------------------------------------------
# UNION -> | or union()      O(len(A)+len(B))
# ------------------------------------------------
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

print("\nUnion:")
print(set1 | set2)
# or
print(set1.union(set2))

# ------------------------------------------------
# INTERSECTION -> & or intersection()      O(min(n,m))
# ------------------------------------------------
print("\nIntersection:")
print(set1 & set2)
# or
print(set1.intersection(set2))

# ------------------------------------------------
# DIFFERENCE -> - or difference()      O(n)
# ------------------------------------------------
print("\nDifference (set1 - set2):")
print(set1 - set2)
# or
print(set1.difference(set2))

# ------------------------------------------------
# SYMMETRIC DIFFERENCE -> ^      O(len(A)+len(B))
# ------------------------------------------------
print("\nSymmetric Difference:")
print(set1 ^ set2)

# ------------------------------------------------
# SUBSET      O(n)
# ------------------------------------------------
A = {1, 2}
B = {1, 2, 3, 4}

print("\nIs A subset of B?")
print(A.issubset(B))

# ------------------------------------------------
# SUPERSET      O(n)
# ------------------------------------------------
print("\nIs B superset of A?")
print(B.issuperset(A))

# ------------------------------------------------
# DISJOINT      O(min(n,m))
# ------------------------------------------------
X = {1, 2}
Y = {5, 6}

print("\nAre X and Y disjoint?")
print(X.isdisjoint(Y))

# ------------------------------------------------
# CLEAR SET      O(n)
# ------------------------------------------------
students.clear()

print("\nAfter clear():")
print(students)

# ------------------------------------------------
# CHECK EMPTY
# ------------------------------------------------
print("\nIs Set Empty?", len(students) == 0)