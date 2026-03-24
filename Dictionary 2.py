# Dictionary create
marks = {
    "Math": 80,
    "English": 75,
    "Computer": 90
}

# Loop se print
for subject, score in marks.items():
    print(subject, ":", score)

# Check key exist
if "Math" in marks:
    print("Math is present")

# Get total marks
total = sum(marks.values())
print("Total Marks:", total)