from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
database = client["hospital"]
patients = database["Patient_info"]

patients.delete_many({})

patients.insert_many([
    {"name": "Rohit", "disease": "Fever", "bill_amount": 25000},
    {"name": "Anita", "disease": "Diabetes", "bill_amount": 45000},
    {"name": "Suresh", "disease": "Asthma", "bill_amount": 32000},
    {"name": "Priya", "disease": "Diabetes", "bill_amount": 55000},
    {"name": "Amit", "disease": "Flu", "bill_amount": 18000}
])

print("Patients with bill amount between 20000 and 50000:")
for patient in patients.find({"bill_amount": {"$gte": 20000, "$lte": 50000}}):
    print(patient)

patients.update_one({"name": "Rohit"}, {"$set": {"disease": "Malaria"}})

print("Rohit:", patients.find_one({"name": "Rohit"}))

print("Top 5 patients by bill amount:")
for patient in patients.find().sort("bill_amount", -1).limit(5):
    print(patient)

print("Highest bill:")
print(patients.find().sort("bill_amount", -1).limit(1)[0]["bill_amount"])

print("Diabetes patients:")
for patient in patients.find({"disease": "Diabetes"}):
    print(patient)

print("Patients sorted by bill amount in descending order:")
for patient in patients.find().sort("bill_amount", -1):
    print(patient)
