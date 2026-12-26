import pandas as pd
from modules.data_preprocessing import (
    load_dataset,
    clean_dataset
)
from modules.ticket_processor import process_tickets

#load dataset
df = load_dataset("data/customer_support_tickets.csv")
df = clean_dataset(df)

#test the 1st 5 tickets
test_df = df.head(5).copy()

print("\nStarting batch ticket analysis..")

analyed_df = process_tickets(test_df)

print("\nAnalysis Results:")
print(
    analyed_df[
        [
            "Ticket_ID",
            "category",
            "sentiment",
            "priority",
            "summary"
        ]
    ].to_string(index=False)
)

print("\nBatch Processing Completed.")