#    O(N) = linear

def find_paper(papers, name):
    for paper in papers:
        if paper == name:
            return True
    return False

papers = ["Anita", "Bharat", "karan"," Diya", " Isha", "Dev"]

search_name = "karan"

result = find_paper(papers, search_name)

if result:
    print("Paper found")
else:
    print("Not found")