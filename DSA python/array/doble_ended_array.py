from collections import deque

# ---------------- CREATE DEQUE ----------------

dq = deque([10, 20, 30])

print("Original Deque:")
print(dq)

# ------------------------------------------------
# INSERT AT REAR (RIGHT)      O(1)
# ------------------------------------------------
dq.append(40)
print("\nAfter append(40):")
print(dq)

# ------------------------------------------------
# INSERT AT FRONT (LEFT)      O(1)
# ------------------------------------------------
dq.appendleft(5)
print("\nAfter appendleft(5):")
print(dq)

# ------------------------------------------------
# ACCESS FRONT ELEMENT      O(1)
# ------------------------------------------------
print("\nFront Element:", dq[0])

# ------------------------------------------------
# ACCESS REAR ELEMENT      O(1)
# ------------------------------------------------
print("Rear Element:", dq[-1])

# ------------------------------------------------
# DELETE FROM REAR      O(1)
# ------------------------------------------------
removed = dq.pop()
print("\nRemoved from Rear:", removed)
print(dq)

# ------------------------------------------------
# DELETE FROM FRONT      O(1)
# ------------------------------------------------
removed = dq.popleft()
print("\nRemoved from Front:", removed)
print(dq)

# ------------------------------------------------
# INSERT MULTIPLE ELEMENTS AT REAR      O(k)
# ------------------------------------------------
dq.extend([50, 60, 70])
print("\nAfter extend([50, 60, 70]):")
print(dq)

# ------------------------------------------------
# INSERT MULTIPLE ELEMENTS AT FRONT      O(k)
# ------------------------------------------------
dq.extendleft([3, 2, 1])
print("\nAfter extendleft([3, 2, 1]):")
print(dq)

# ------------------------------------------------
# SEARCH ELEMENT      O(n)
# ------------------------------------------------
print("\nIs 30 Present?", 30 in dq)
print("Is 100 Present?", 100 in dq)

# ------------------------------------------------
# COUNT OCCURRENCES      O(n)
# ------------------------------------------------
dq.append(20)
print("\nAfter Adding Another 20:")
print(dq)
print("Count of 20:", dq.count(20))

# ------------------------------------------------
# SIZE OF DEQUE      O(1)
# ------------------------------------------------
print("\nSize of Deque:", len(dq))

# ------------------------------------------------
# ROTATE RIGHT      O(k)
# ------------------------------------------------
dq.rotate(2)
print("\nAfter rotate(2):")
print(dq)

# ------------------------------------------------
# ROTATE LEFT      O(k)
# ------------------------------------------------
dq.rotate(-2)
print("\nAfter rotate(-2):")
print(dq)

# ------------------------------------------------
# REVERSE TRAVERSAL
# ------------------------------------------------
print("\nReverse Traversal:")
for item in reversed(dq):
    print(item)

# ------------------------------------------------
# NORMAL TRAVERSAL
# ------------------------------------------------
print("\nForward Traversal:")
for item in dq:
    print(item)

# ------------------------------------------------
# REVERSE THE DEQUE      O(n)
# ------------------------------------------------
dq.reverse()
print("\nAfter reverse():")
print(dq)

# ------------------------------------------------
# CLEAR THE DEQUE      O(n)
# ------------------------------------------------
dq.clear()
print("\nAfter clear():")
print(dq)

# ------------------------------------------------
# CHECK IF EMPTY      O(1)
# ------------------------------------------------
print("Is Deque Empty?", len(dq) == 0)