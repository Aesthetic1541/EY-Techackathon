import pandas as pd
import random

# Step 1: Expanded lists of names, specialties, and cities (including Indian names)
first_names = [
    "Aarav", "Vivaan", "Aditya", "Sai", "Ishaan", "Rohan", 
    "Ananya", "Sanya", "Aisha", "Priya", "Neha", "Kavya",
    "John", "Mary", "Robert", "Patricia", "James", "Linda"
]

last_names = [
    "Sharma", "Verma", "Patel", "Reddy", "Singh", "Kumar",
    "Gupta", "Mehta", "Smith", "Johnson", "Brown", "Taylor"
]

specialties = [
    "Cardiology", "Dermatology", "Pediatrics", "Orthopedics", 
    "Neurology", "Oncology", "ENT", "Psychiatry", "General Medicine"
]

cities = [
    "Mumbai", "Delhi", "Bengaluru", "Chennai", "Kolkata", "Hyderabad",
    "Pune", "Ahmedabad", "Jaipur", "Lucknow", "New York", "Los Angeles",
    "Chicago", "Houston"
]

states = [
    "MH", "DL", "KA", "TN", "WB", "TG", "GJ", "RJ", "UP", "NY", "CA", "IL", "TX"
]

# Step 2: Functions to create fake phone numbers and license IDs
def fake_phone():
    return f"+91-{random.randint(60000,99999)}-{random.randint(1000,9999)}"

def fake_license():
    return f"LIC{random.randint(10000,99999)}"

# Step 3: Generate 200 fake providers
num_providers = 200
data = []

for i in range(num_providers):
    entry = {
        "Provider_ID": i + 1,
        "Name": f"{random.choice(first_names)} {random.choice(last_names)}",
        "Specialty": random.choice(specialties),
        "Phone": fake_phone(),
        "Address": f"{random.randint(1,999)} {random.choice(['MG Road','Main St','Park Lane','1st Avenue'])}, {random.choice(cities)}, {random.choice(states)}",
        "License": fake_license(),
    }
    data.append(entry)

# Step 4: Introduce some errors (simulate wrong data)
for i in range(15):  # ~7% error
    wrong_row = random.choice(data)
    wrong_row["Phone"] = "000-000-0000"

# Step 5: Save to CSV
df = pd.DataFrame(data)
df.to_csv("providers.csv", index=False)
print("✅ Created 'providers.csv' with 200 diverse providers (Indian + global names)")
