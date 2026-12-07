from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
database = client["company"]
employees = database["Employee_info"]

employees.delete_many({})

employees.insert_many([
    {"name": "Anita", "department": "HR", "salary": 45000},
    {"name": "Rohit", "department": "IT", "salary": 55000},
    {"name": "Sunita", "department": "Sales", "salary": 35000},
    {"name": "Amit", "department": "HR", "salary": 40000},
    {"name": "Neha", "department": "Finance", "salary": 60000}
])

print("Employees with salary between 30000 and 50000:")
for employee in employees.find({"salary": {"$gte": 30000, "$lte": 50000}}):
    print(employee)

employees.update_one({"name": "Anita"}, {"$set": {"department": "Admin"}})

print("Anita:", employees.find_one({"name": "Anita"}))

print("Top 3 employees by salary:")
for employee in employees.find().sort("salary", -1).limit(3):
    print(employee)

print("Highest salary:")
print(employees.find().sort("salary", -1).limit(1)[0]["salary"])

print("HR department employees:")
for employee in employees.find({"department": "HR"}):
    print(employee)

print("Employees sorted by salary in descending order:")
for employee in employees.find().sort("salary", -1):
    print(employee)
