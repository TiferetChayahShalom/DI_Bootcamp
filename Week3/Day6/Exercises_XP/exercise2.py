import json

# Create the Python dictionary directly
data = {
    "company": {
    "employee": {
            "name": "emma",
            "payable": {
                "salary": 7000,
                "bonus": 800
            }
        }
    }
}

# Access salary
salary = data["company"]["employee"]["payable"]["salary"]
print("Salary:", salary)

# Add birth_date
data["company"]["employee"]["birth_date"] = "1995-05-15"

# Save modified JSON
with open("Week3/Day6/Exercises_XP/modified_employee.json", "w") as file:
    json.dump(data, file, indent=4)

print("Modified JSON saved successfully!")