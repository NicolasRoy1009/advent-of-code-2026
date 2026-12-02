import heapq

class Day01_Object:
    def __init__(self, id, count):
        self.id = int(id)
        self.count = count  # Check if basic increment is better

    def __lt__(self, other):
        return self.count < other.count
    
    def __repr__(self):
        return self.__str__()

    def __str__(self):
        return f"{self.id}"


# Multiply all the id in the list
def multiply_list(list):
    i = 1
    for d in list:
        i = i * d.id
    return i

lines = []
with open("./inputs/input-day01.txt", "r") as file:
    lines = file.readlines()

# Count occurences
count = {}
for l in lines:
    l = int(l)
    if l in count:
        count[l] = count[l] + 1
    else:
        count[l] = 1

# Create day01_object and place them in heap
monceau = []
for k, v in count.items():
    d = Day01_Object(k,v)
    print(f"{d.id}, {d.count}")
    heapq.heappush(monceau, d)

id_most_frequent = heapq.nlargest(3, monceau)
id_least_frequent = heapq.nsmallest(3, monceau)
answer_most = multiply_list(id_most_frequent)
answer_least = multiply_list(id_least_frequent)
print(f"Most frequent id: {id_most_frequent}\nAnswer for day01 / Question 01: {answer_most}\n")
print(f"Least frequent id: {id_least_frequent}\nAnswer for day01 / Question 02: {answer_least}")
