import pandas as pd
import random
from datetime import datetime, timedelta

#Making the data generation reproducible
random.seed(42)

#Number of customer support tickets
NUM_TKT = 300

#Customer support ticket templates
ticket_templates = {
    "Product Complaint":[
        "The product I purchased stopped working after a few days. I need assistance.",
        "The item received is defective and does not function as expected.",
        "I purchased this product recently, but it has developed a serious issue.",
        "The product quality is disappointing and I would like a replacement.",
        "The device keeps malfunctioning despite following the instructions."
    ],

    "Payment Issue": [
        "My payment was deducted but the order was not confirmed.",
        "I was charged twice for the same transaction.",
        "The payment failed but money was deducted from my bank account.",
        "I am unable to complete my payment using my card.",
        "The transaction is showing as pending even though the amount was debited."
    ],

    "Refund Request":[
        "I cancelled my order but have not received my refund.",
        "Please let me know when my refund will be processed.",
        "The returned product was received but the refund is still pending.",
        "I would like to request a refund for my recent purchase.",
        "My refund has been delayed beyond the expected processing period."
    ],

    "Delivery Delay":[
        "My order has not arrived even though the expected delivery date has passed.",
        "The tracking information has not been updated for several days.",
        "My shipment is delayed and I need an update on its status.",
        "The delivery agent has not contacted me regarding my package.",
        "I urgently need my order but the shipment is still in transit."
    ],

    "Account Access":[
        "I cannot log in to my account despite entering the correct password.",
        "I am unable to reset my password using the registered email address.",
        "My account appears to be locked and I cannot access my profile.",
        "I am not receiving the verification code required to log in.",
        "I need assistance recovering access to my account."
    ],

    "Technical Support":[
        "The application crashes whenever I try to open it.",
        "I am experiencing repeated errors while using the application.",
        "The website is loading very slowly and some features are not working.",
        "I am unable to complete an operation because of a technical error.",
        "The application stopped responding after the latest update."
    ],

    "Subscription Issue":[
        "I was charged for a subscription that I thought I had cancelled.",
        "My subscription renewal failed even though my payment method is valid.",
        "I want to change my current subscription plan.",
        "The premium features are unavailable despite my active subscription.",
        "I would like assistance cancelling my subscription."
    ],

    "General Enquiry":[
        "I would like to know more about the available product features.",
        "Can you explain the return and replacement policy?",
        "I need information about the warranty coverage.",
        "Please help me understand the available payment options.",
        "I would like to know how to contact your support team."
    ]
}

channels = ["Email", "Web", "Chat", "Phone"]

products = [
    "Laptop", "Smartphone", "SmartWatch",
    "Tablet", "Headphones", "Software",
    "Subscription", "Other"
]

customer_tiers = ["Standard", "Premium", "VIP"]

resolution_statuses = ["Open", "In Progress", "Resolved", "Pending"]

#Generate customer support records
records = []

start_date  = datetime(2026,1,1)

for i in range (NUM_TKT):
    category = random.choice(list(ticket_templates.keys()))

    ticket_text = random.choice(ticket_templates[category])

    created_date = start_date + timedelta(
        days= random.randint(0,350),
        hours= random.randint(0,23),
        minutes= random.randint(0,59)
    )

    record = {
        "Ticket_ID" : f"TKT{1001+ i}",
        "Customer_ID": f"CUST{random.randint(101,180)}",
        "Created_Date": created_date.strftime("%Y-%m-%d"),
        "Channel": random.choice(channels),
        "Product": random.choice(products),
        "Customer_tier": random.choice(customer_tiers),
        "Previous_Contacts": random.randint(0,5),
        "Ticket_Text": ticket_text,
        "Resolution_Status": random.choice(resolution_statuses)
    }

    records.append(record)

#Create DateFrame
df = pd.DataFrame(records)

#Save dataset
output_path = "data/customer_support_tickets.csv"

df.to_csv(output_path, index=False)

print("Customer support dataset generated successfully!")
print(f"Total records: {len(df)}")
print(f"Total columns: {len(df.columns)}")
print(f"Saved to: {output_path  }")