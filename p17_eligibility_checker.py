age = int(input("Age: "))
citizen = input("Indian citizen? (y/n): ").lower() == "y"
licence = input("Has driving licence? (y/n): ").lower() == "y"

print("Voting:", "Eligible" if age >= 18 and citizen else "Not eligible")
print("Driving:", "Eligible" if age >= 18 and licence else "Not eligible")
print("Employment:", "Eligible" if age >= 18 else "Not eligible")
