import pandas as pd
import random

contract_types = [
    "Employment Agreement",
    "Software Development Agreement",
    "Consulting Agreement",
    "Service Agreement",
    "Non-Disclosure Agreement",
    "Vendor Agreement",
    "Rental Agreement",
    "Internship Agreement",
    "Freelance Agreement",
    "Partnership Agreement"
]

companies = [
    "ABC Technologies",
    "NextGen Solutions",
    "FutureTech",
    "CodeCraft",
    "Smart Systems",
    "DataWorks",
    "TechNova",
    "DigitalEdge",
    "CloudSoft",
    "InnovateX"
]

cities = [
    "Kochi",
    "Bangalore",
    "Chennai",
    "Mumbai",
    "Hyderabad",
    "Pune"
]

records = []

for contract_type in contract_types:

    for i in range(50):

        company1 = random.choice(companies)
        company2 = random.choice(companies)
        city = random.choice(cities)

        text = (
            f"This {contract_type} is entered into between "
            f"{company1} and {company2} located in {city}. "
            f"The agreement defines responsibilities, payment terms, "
            f"confidentiality obligations, duration, and termination conditions."
        )

        records.append({
            "text": text,
            "label": contract_type
        })

df = pd.DataFrame(records)

df.to_csv("contract_dataset.csv", index=False)

print("500 records created successfully!")