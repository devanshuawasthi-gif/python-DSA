import heapq

# ---------------- PRIORITY QUEUE ----------------
# Lower priority number = Higher priority
# Example:
# Priority 1 -> Emergency
# Priority 2 -> Serious
# Priority 3 -> Normal

hospital = []

# ------------------------------------------------
# Insert (Push) Operation
# Adds a new patient into the priority queue.
# Time Complexity: O(log n)
# ------------------------------------------------
heapq.heappush(hospital, (2, "Ravi"))
heapq.heappush(hospital, (1, "Priya"))
heapq.heappush(hospital, (3, "Karan"))
heapq.heappush(hospital, (1, "Ankit"))

print("After Inserting Patients:")
print(hospital)

# ------------------------------------------------
# Display Queue
# Shows all patients currently in the queue.
# ------------------------------------------------
print("\nPriority Queue:")
for patient in hospital:
    print(patient)

# ------------------------------------------------
# Peek Operation
# Shows the highest-priority patient without removing.
# Time Complexity: O(1)
# ------------------------------------------------
print("\nHighest Priority Patient:", hospital[0])

# ------------------------------------------------
# Size Operation
# Returns the total number of patients.
# Time Complexity: O(1)
# ------------------------------------------------
print("\nQueue Size:", len(hospital))

# ------------------------------------------------
# Is Empty Operation
# Checks whether the priority queue is empty.
# Time Complexity: O(1)
# ------------------------------------------------
print("\nIs Queue Empty?", len(hospital) == 0)

# ------------------------------------------------
# Remove (Pop) Operation
# Removes and returns the highest-priority patient.
# Time Complexity: O(log n)
# ------------------------------------------------
served = heapq.heappop(hospital)
print("\nServed Patient:", served)

print("\nQueue After Removing Highest Priority:")
print(hospital)

# ------------------------------------------------
# Push Another Patient
# ------------------------------------------------
heapq.heappush(hospital, (0, "Emergency Patient"))

print("\nAfter Adding Emergency Patient:")
print(hospital)

# ------------------------------------------------
# Peek Again
# ------------------------------------------------
print("\nHighest Priority Patient:", hospital[0])

# ------------------------------------------------
# Pop All Elements
# Removes every patient according to priority.
# ------------------------------------------------
print("\nServing All Patients:")

while hospital:
    patient = heapq.heappop(hospital)
    print(patient)

# ------------------------------------------------
# Check Queue After Removing Everything
# ------------------------------------------------
print("\nQueue After Serving Everyone:")
print(hospital)

print("Is Queue Empty?", len(hospital) == 0)


#--> example of priority queue simple


import heapq

# Create an empty Priority Queue
pq = []

# Insert elements (priority, value)
heapq.heappush(pq, (3, "Low Priority"))
heapq.heappush(pq, (1, "High Priority"))
heapq.heappush(pq, (2, "Medium Priority"))

print("Priority Queue:")
print(pq)

# Peek (highest priority element)
print("\nHighest Priority Element:")
print(pq[0])

# Remove elements one by one
print("\nServing Elements:")

while pq:
    print(heapq.heappop(pq))