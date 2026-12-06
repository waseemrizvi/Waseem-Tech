print("================================")
print("       STUDENT RECORD SYSTEM")
print("================================")

# Step 1: Create a list of students

students = [
    {
        "roll_no": 101,
        "name": "Ali",
        "age": 18
    },
    {
        "roll_no": 102,
        "name": "Ahmed",
        "age": 19
    },
    {
        "roll_no": 103,
        "name": "Usman",
        "age": 17
    }
]

# Step 2: Take roll number from user

roll_no = int(input("\nEnter Student Roll Number: "))

# Step 3: Search student using for loop

found = False

for student in students:

    if student["roll_no"] == roll_no:

        print("\nStudent Found!")
        print("----------------------")
        print("Roll Number:", student["roll_no"])
        print("Name:", student["name"])
        print("Age:", student["age"])

        found = True
        break

# Step 4: If student does not exist

if found == False:
    print("\nStudent Not Found!")