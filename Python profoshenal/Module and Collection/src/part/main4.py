from collections import defaultdict

grouped = defaultdict(list)
grouped["cs"].append("reza")
grouped["ce"].append("arshan")
grouped["cs"].append("ehsan")
grouped["ce"].append("ali")

print(grouped)

from collections import defaultdict

numbers = int(input("Enter the number of students: "))
reshte = defaultdict(list)
for i in range(numbers):
    Reshte = input("what is student's Reshte? ")
    student = input("what is student's name in this reshte? ")
