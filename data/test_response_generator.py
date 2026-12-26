from modules.ticket_analyzer import analyze_ticket
from modules.response_generator import generate_customer_response
from modules.suggestion_generator import generate_suggestions

ticket = """
I placed an order 5 days ago, but still has not been delivered.
The tracking information has not been updated.
I am extremely disappointed with the delay.
"""

#Analyze ticket
analysis = analyze_ticket(ticket)

#Generate resonse
customer_response = generate_customer_response(ticket, analysis)

#Generate suggested actions
suggested_actions = generate_suggestions(ticket, analysis)

print("\n Ticket Analysis")
print("\n-----------------")

for key, value in analysis.items():
    print(f"{key}: {value}")

print("\n Generated Customer Response")
print("\n-----------------------------")
print(customer_response)

print("\nSuggestion Actions")
print("\n------------------")
print(suggested_actions)
