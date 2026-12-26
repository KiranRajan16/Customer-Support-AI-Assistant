import pandas as pd

Required_columns = [
    "Ticket_ID",
    "Customer_ID",
    "Created_Date",
    "Channel",
    "Product",
    "Customer_tier",
    "Previous_Contacts",
    "Ticket_Text",
    "Resolution_Status"
]

def validate_dataset(df):
    """Validate the customer support dataset."""

    validation_result = {}

    #Check required columns
    validation_result["Missing Columns"] = [
        col for col in Required_columns
        if col not in df.columns
    ]

    #check duplicate ticket ids
    validation_result["Duplicate Ticket IDs"] = (
        df["Ticket_ID"].duplicated().sum()
        if "Ticket_ID" in df.columns else None
    )

    #check missing values
    validation_result["Missing Values"] = (
        df.isnull().sum().sum()
    )

    #check empty ticket messages
    validation_result["Empty Ticket Messages"] = (
        df["Ticket_Text"].str.strip().eq("").sum()
        if "Ticket_Text" in df.columns else None
    )

    #check invalid previous contacts
    validation_result["Invalid Previous Contacts"] = (
        (~df["Previous_Contacts"].between(0,100)).sum()
        if "Previous_Contacts" in df.columns else None
    )

    #check invalid dates
    validation_result["Invalid Dates"] = (
        df["Created_Date"].isna().sum()
        if "Created_Date" in df.columns else None
    )

    return validation_result