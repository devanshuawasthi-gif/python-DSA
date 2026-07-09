signups = [
    "ravi@gmail.com",
    "priya@gmail.com",
    "ravi@gmail.com",
    "sneha@gmail.com",
    "priya@gmail.com",
    "karan@gamil.com",
    "ravi@gmail.com"
]

def remove_dup(emails):
    seen = set()
    unique = []
    
    for email in emails:
        if email not in seen:
            unique.append(email)
            seen.add(email)
        return unique
    
clean = remove_dup(signups)
print(clean)