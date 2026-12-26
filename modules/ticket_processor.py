import pandas as pd
from modules.ticket_analyzer import analyze_ticket

def process_tickets(df):
    results = []

    for index, row in df.iterrows():
        print(
            f"Analyzing ticket {index + 1}"
            f"of {len(df)}: {row['Ticket_ID']}"
        )

        try:
            analysis = analyze_ticket(row['Ticket_Text'])
            results.append(analysis)
        except Exception as e:
            print(f"Error analyzing {row['Ticket_ID']}: {e}")

            results.append({
                "category":"Analysis Failed",
                "sentiment": "Unknown",
                "priority": "Unknown",
                "summary": "Analysis could not be completed.",
                "key_issue": "Please retry this ticket."
            })

    analysis_df = pd.DataFrame(results)

    return pd.concat(
        [df.reset_index(drop = True), analysis_df],
        axis=1
    )

