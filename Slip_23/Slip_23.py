text = "Hello! user_123 @ domain.com"

counts = {'chars': 0, 'digits': 0, 'symbols': 0}
for char in text:
    if char.isalpha(): counts['chars'] += 1
    elif char.isdigit(): counts['digits'] += 1
    elif not char.isspace(): counts['symbols'] += 1

print("String analysis results:", counts)
