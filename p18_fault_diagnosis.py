RULES = [
    ({"no_start", "lights_dim"}, "Battery is weak"),
    ({"no_start", "lights_ok"}, "Starter motor problem"),
    ({"overheating", "low_coolant"}, "Coolant leak"),
    ({"brake_noise"}, "Brake pads worn out"),
]
print("Symptoms: no_start, lights_dim, lights_ok, overheating, low_coolant, brake_noise")
symptoms = {s.strip() for s in input("Enter symptoms (comma separated): ").split(",")}
found = [fault for needed, fault in RULES if needed <= symptoms]
print("Diagnosis:", ", ".join(found) or "Unknown fault, see a mechanic")
