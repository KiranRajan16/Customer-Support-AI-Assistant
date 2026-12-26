from modules.ticket_analyzer import analyze_ticket

sample_ticket = """
The headphones I received are damaged.
The left side is not working, and I would like a replacement.
The application keeps showing an authentication error.
"""

result = analyze_ticket(sample_ticket)

print("\n AI ticket Analysis Results")
print("\n-----------------------------")
print("Result:",result)

for key, value in result.items():
    print(f"{key}: {value}")