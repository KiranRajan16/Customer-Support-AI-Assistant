import pandas as pd

#Load customer_support_tickets csv file
df = pd.read_csv("data/customer_support_tickets.csv")

print("\n==============Dataset Overview=============")

#Display dataset dimensions
print("\nDataset Shape:")
print(df.shape)

#Display column names
print("\nColumn Names:")
print(df.columns.to_list)

#Display first 5 records
print("\nFirst 5 records:")
print(df.head())

#Display Dataset Information
print("\nDataset Information:")
df.info()

#Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

#Check duplicate values
print("\nDuplicate Records:")
print(df.duplicated().sum())

#Check unique Ticket IDs
print("\nUnique Ticket_IDs:")
print(df['Ticket_ID'].nunique())

#Check unique Customer IDs
print("\nUnique Customer_IDs:")
print(df['Customer_ID'].nunique())

#Explore ticket channels
print("\nTickets by channels:")
print(df["Channel"].value_counts())

#Explore Products
print("\nTickets by product:")
print(df["Product"].value_counts())

#Explore customer tiers
print("\nTickets by Customer Tier:")
print(df["Customer_tier"].value_counts())

#Explore resolution status
print("\nTickets by Resolution Status:")
print(df["Resolution_Status"].value_counts())

#Explore Ticket text
print("\nTickets Text Examples:")
print(df["Ticket_Text"].head(10).to_string(index=False))

#Date Range
df["Created_Date"] = pd.to_datetime(df["Created_Date"])

print("\nTicket Date Range:")
print("Earliest:", df["Created_Date"].min())
print("Latest:", df["Created_Date"].max())

print("\n==============Exploration Completed=============")
