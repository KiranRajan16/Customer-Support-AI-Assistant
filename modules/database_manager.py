import sqlite3
import os
import pandas as pd
from datetime import datetime

DB_PATH = "data/ticket_history.db"

def initialize_database():
    os.makedirs("data", exist_ok=True)

    with sqlite3.connect(DB_PATH) as connections:
        cursor = connections.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS ticket_history (
                ticket_id TEXT PRIMARY KEY,
                customer_id TEXT,
                created_date TEXT,
                channel TEXT,
                product TEXT,
                customer_tier TEXT,
                previous_contacts INTEGER,
                ticket_text TEXT,
                resolution_status TEXT,
                category TEXT,
                sentiment TEXT,
                priority TEXT,
                summary TEXT,
                key_issue TEXT,
                customer_response TEXT,
                suggestions TEXT,
                source_file TEXT,
                analyzed_at TEXT
            )
        """)
    connections.commit()

def save_ticket_analysis(
        ticket,
        analysis,
        customer_response,
        suggestions,
        source_file
):
    initialize_database()

    with sqlite3.connect(DB_PATH) as connections:
        connections.execute(
            """
            INSERT INTO ticket_history(
                ticket_id,
                customer_id,
                created_date,
                channel,
                product,
                customer_tier,
                previous_contacts,
                ticket_text,
                resolution_status,
                category,
                sentiment,
                priority,
                summary,
                key_issue,
                customer_response,
                suggestions,
                source_file,
                analyzed_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)

            ON CONFLICT(ticket_id) DO UPDATE SET

            customer_id = excluded.customer_id,
            created_date = excluded.created_date,
            channel = excluded.channel,
            product = excluded.product,
            customer_tier = excluded.customer_tier,
            previous_contacts = excluded.previous_contacts,
            ticket_text = excluded.ticket_text,
            resolution_status = excluded.resolution_status,
            category = excluded.category,
            sentiment = excluded.sentiment,
            priority = excluded.priority,
            summary = excluded.summary,
            key_issue = excluded.key_issue,
            customer_response = excluded.customer_response,
            suggestions = excluded.suggestions,
            source_file = excluded.source_file,
            analyzed_at = excluded.analyzed_at
            """,
            (
                str(ticket['Ticket_ID']),
                str(ticket['Customer_ID']),
                str(ticket['Created_Date']),
                str(ticket['Channel']),
                str(ticket['Product']),
                str(ticket['Customer_tier']),
                str(ticket['Previous_Contacts']),
                str(ticket['Ticket_Text']),
                str(ticket['Resolution_Status']),

                analysis['category'],
                analysis['sentiment'],
                analysis['priority'],
                analysis['summary'],
                analysis['key_issue'],

                customer_response,
                suggestions,

                source_file,
                datetime.now().isoformat(timespec="seconds")
            )
        )

def get_ticket_history():

    initialize_database()

    with sqlite3.connect(DB_PATH) as connections:
        df = pd.read_sql_query(
            """
            SELECT * 
            FROM ticket_history
            ORDER BY analyzed_at DESC
            """,
            connections
        )
    return df 