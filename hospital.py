hospital = [
    ["Dr. Rahul", "Ravi", "Paracetamol", "Hyderabad", "20-12-2026"],
    ["Dr. Priya", "Sneha", "Vitamin Tablets", "Secunderabad", "22-12-2026"],
    ["Dr. Arjun", "Kiran", "Antibiotics", "Kondapur", "25-12-2026"]
]

for h in hospital:
    print("Doctor:", h[0])
    print("Patient:", h[1])
    print("Medicine:", h[2])
    print("Hospital Branch:", h[3])
    print("Appointment Date:", h[4])
    print("-------------------")