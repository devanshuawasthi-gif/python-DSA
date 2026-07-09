# ---------------- ARRAY OPERATIONS ----------------

marks = [22, 65, 56, 89, 87, 66, 23, 45, 66]

print("Original Array:", marks)

# ---------------------------------------------------
# ADD TO END -> append()      O(1)
# ---------------------------------------------------
marks.append(100)
print("\nAfter append(100):")
print(marks)

# ---------------------------------------------------
# INSERT AT SPECIFIC INDEX -> insert()      O(n)
# ---------------------------------------------------
marks.insert(2, 55)
print("\nAfter insert(2, 55):")
print(marks)

# ---------------------------------------------------
# ACCESS ELEMENTS      O(1)
# ---------------------------------------------------
print("\nAccess Operations:")
print("First Element :", marks[0])
print("Third Element :", marks[2])
print("Last Element  :", marks[-1])

# ---------------------------------------------------
# UPDATE ELEMENT      O(1)
# ---------------------------------------------------
marks[1] = 70
print("\nAfter Updating index 1:")
print(marks)

# ---------------------------------------------------
# DELETE LAST ELEMENT -> pop()      O(1)
# ---------------------------------------------------
removed = marks.pop()
print("\nRemoved Last Element:", removed)
print(marks)

# ---------------------------------------------------
# DELETE BY INDEX -> pop(index)      O(n)
# ---------------------------------------------------
removed = marks.pop(2)
print("\nRemoved Element at Index 2:", removed)
print(marks)

# ---------------------------------------------------
# REMOVE BY VALUE -> remove()      O(n)
# ---------------------------------------------------
marks.remove(87)
print("\nAfter Removing Value 87:")
print(marks)

# ---------------------------------------------------
# SEARCH ELEMENT -> in      O(n)
# ---------------------------------------------------
print("\nSearch Operation:")
print("66 exists?", 66 in marks)
print("100 exists?", 100 in marks)

# ---------------------------------------------------
# FIND INDEX -> index()      O(n)
# ---------------------------------------------------
print("\nIndex of 66:", marks.index(66))

# ---------------------------------------------------
# COUNT OCCURRENCES -> count()      O(n)
# ---------------------------------------------------
print("\nCount of 66:", marks.count(66))

# ---------------------------------------------------
# SLICING      O(k)
# ---------------------------------------------------
print("\nSlicing:")
print("marks[1:4] =", marks[1:4])
print("marks[::2] =", marks[::2])

# ---------------------------------------------------
# TRAVERSE LEFT TO RIGHT
# ---------------------------------------------------
print("\nTraverse (For Each):")
for mark in marks:
    print(mark)

print("\nTraverse (Using Index):")
for i in range(len(marks)):
    print(marks[i])

# ---------------------------------------------------
# TRAVERSE RIGHT TO LEFT
# ---------------------------------------------------
print("\nReverse Traverse (reversed()):")
for mark in reversed(marks):
    print(mark)

print("\nReverse Traverse (Slicing):")
for mark in marks[::-1]:
    print(mark)

print("\nReverse Traverse (Index):")
for i in range(len(marks) - 1, -1, -1):
    print(marks[i])

# ---------------------------------------------------
# SORT ASCENDING      O(n log n)
# ---------------------------------------------------
marks.sort()
print("\nSorted Array:")
print(marks)

# ---------------------------------------------------
# SORT DESCENDING      O(n log n)
# ---------------------------------------------------
marks.sort(reverse=True)
print("\nSorted in Descending Order:")
print(marks)

# ---------------------------------------------------
# REVERSE ARRAY      O(n)
# ---------------------------------------------------
marks.reverse()
print("\nReversed Array:")
print(marks)

# ---------------------------------------------------
# FIND MAXIMUM      O(n)
# ---------------------------------------------------
print("\nMaximum Element:", max(marks))

# ---------------------------------------------------
# FIND MINIMUM      O(n)
# ---------------------------------------------------
print("Minimum Element:", min(marks))

# ---------------------------------------------------
# SUM OF ELEMENTS      O(n)
# ---------------------------------------------------
print("Sum of Elements:", sum(marks))

# ---------------------------------------------------
# LENGTH OF ARRAY      O(1)
# ---------------------------------------------------
print("Length of Array:", len(marks))

# ---------------------------------------------------
# COPY ARRAY      O(n)
# ---------------------------------------------------
copy_marks = marks.copy()
print("\nCopied Array:")
print(copy_marks)

# ---------------------------------------------------
# CLEAR ARRAY      O(n)
# ---------------------------------------------------
copy_marks.clear()
print("\nAfter Clearing Copied Array:")
print(copy_marks)