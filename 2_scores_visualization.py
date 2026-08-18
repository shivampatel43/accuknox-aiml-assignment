# Problem 2: Get student scores, find the average, and make a bar chart
#
# There is no fixed public API for student scores, so I made up a small
# sample list of students and scores to work with (like the API already
# gave me this data as JSON). If you had a real API, you would just
# call requests.get(api_url).json() and use that instead of "scores" below.

import matplotlib.pyplot as plt

# Pretend this came from an API response
scores = [
    {"name": "Aarav", "score": 78},
    {"name": "Bhavya", "score": 92},
    {"name": "Chirag", "score": 65},
    {"name": "Diya", "score": 88},
    {"name": "Esha", "score": 74},
]

# Step 1: Calculate the average
total = 0
for student in scores:
    total = total + student["score"]

average = total / len(scores)
print("Average score is:", average)

# Step 2: Make a bar chart
names = []
values = []

for student in scores:
    names.append(student["name"])
    values.append(student["score"])

plt.bar(names, values)
plt.axhline(average, color="red", linestyle="--", label="Average = " + str(round(average, 1)))
plt.xlabel("Student")
plt.ylabel("Score")
plt.title("Student Test Scores")
plt.legend()

plt.savefig("scores_chart.png")
print("Chart saved as scores_chart.png")

plt.show()
