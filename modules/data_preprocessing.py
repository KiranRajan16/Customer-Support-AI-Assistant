import pandas as pd

def load_dataset(file_path):
    """Load Customer support ticket dataset."""

    try: 
        df = pd.read_csv(file_path)
        return df
    except FileNotFoundError:
        raise FileNotFoundError(
            f"Dataset not found at: {file_path}"
        )
    except Exception as e:
        raise Exception(f"Error loading dataset: {e}")

def clean_dataset(df):
    """"Clean and standardize customer support data."""

    df = df.copy()

    #Remove duplicate records
    df = df.drop_duplicates()

    #Remove duplicate TIcket_IDs
    df = df.drop_duplicates(subset=["Ticket_ID"])

    #Standardize text columns
    text_columns = [
        "Ticket_ID",
        "Customer_ID",
        "Channel",
        "Product",
        "Customer_tier",
        "Ticket_Text",
        "Resolution_Status"
    ]

    for column in text_columns:
        df[column] = df[column].astype("string").str.strip()

    #Standardize channel names
    df["Channel"] = df["Channel"].str.title()

    #Standardize customer tiers
    df["Customer_tier"] = df["Customer_tier"].str.title()

    #Standardize resolution status
    df["Resolution_Status"] = df["Resolution_Status"].str.title()

    #Convert Date Column
    df["Created_Date"] = pd.to_datetime(
        df["Created_Date"],
        errors="coerce"
    )

    #Convert previous contacts into numeric values
    df["Previous_Contacts"] = pd.to_numeric(
        df["Previous_Contacts"],
        errors="coerce"
    )

    #Remove records with missing essential information
    df = df.dropna(
        subset = [
            "Ticket_ID",
            "Customer_ID",
            "Created_Date",
            "Ticket_Text"
        ]
    )

    #Remove empty ticket messages
    df = df[
        df["Ticket_Text"].str.strip().ne("")
    ]

    #Validate previous contacts
    df = df[
        df["Previous_Contacts"].between(0,100)
    ]

    #Reset index 
    df = df.reset_index(drop= True)

    return df 