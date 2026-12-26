import streamlit as st
import pandas as pd
import os

from modules.data_preprocessing import clean_dataset
from modules.data_validation import Required_columns
from modules.ticket_analyzer import analyze_ticket
from modules.response_generator import generate_customer_response
from modules.suggestion_generator import generate_suggestions
from modules.database_manager import (
    initialize_database,
    save_ticket_analysis,
    get_ticket_history
)

# Page Configuration
st.set_page_config(
    page_title= "Customer Support AI Assistant",
    layout='wide'
)

#load custom css
def load_css(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        css = file.read()

    st.markdown(
        f"<style>{css}</style>",
        unsafe_allow_html=True  
    )

load_css("styles/style.css")

initialize_database()

# Session State
if "tickets_df" not in st.session_state:
    st.session_state.tickets_df = None

if "source_file" not in st.session_state:
    st.session_state.source_file = "Sample Dataset"

if "last_ai_result" not in st.session_state:
    st.session_state.last_ai_result = None

# Dataset Loading
def load_uploaded_dataset(uploaded_file):
    extension = uploaded_file.name.split(".")[-1].lower()

    if extension == "csv":
        df = pd.read_csv(uploaded_file)
    elif extension in ["xlsx", "xls"]:
        df = pd.read_excel(uploaded_file)
    else:
        raise ValueError("unsupported File Format.")

    df.columns = df.columns.str.strip()

    missing_columns = [
        col for col in Required_columns
        if col not in  df.columns
    ] 

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    cleaned_df = clean_dataset(df)

    if  cleaned_df.empty:
        raise ValueError("no valid  records found in the dataset.")

    return cleaned_df

# Default Dataset 

if st.session_state.tickets_df is None:
    default_path =  "data/cleaned_customer_support_tickets.csv"

    if not os.path.exists(default_path):
        default_path = "data/customer_support_tickets.csv"

    if os.path.exists(default_path):
        default_path = pd.read_csv(default_path)
        st.session_state.tickets_df = clean_dataset(default_path)


# Sidebar
st.sidebar.title("Customer Support AI")
st.sidebar.write("AI-powered ticket intelligence system.")

st.sidebar.divider()

uploaded_file = st.sidebar.file_uploader(
    "Upload Customer Support Dataset",
    type = ["csv", "xlsx", "xls"]
)

if uploaded_file is not None:
    try:
        uploaded_df = load_uploaded_dataset(uploaded_file)
        st.session_state.tickets_df = uploaded_df
        st.session_state.source_file = uploaded_file.name

        st.sidebar.success("Dataset Uploaded Successfully!")

        st.sidebar.write(
            f"valid records: {len(uploaded_df)}"
        )
    except Exception as e:
        st.sidebar.error(str(e))

st.sidebar.divider()

if st.session_state.tickets_df is not None:
    st.sidebar.metric(
        "Total Available Tickets",
        len(st.session_state.tickets_df)
    )

# Check Dataset 
if st.session_state.tickets_df is None:
    st.warning(
        "Please upload a dataset or place the sample CSV inside the data folder."
    )
    st.stop()

df = st.session_state.tickets_df

# Application Header
st.title("Customer Support Ticket Intelligence")
st.write(
    "An AI-powered application for analysing  customer support tickets,"
    "understanding customer sentiment, generating respnses and recommending support actions."
)
st.divider()

# Navigation Tabs
overview_tab, explorer_tab, assistant_tab, history_tab = st.tabs([
    "Dashboard Overview",
    "Ticket Explorer",
    "AI Assistant",
    "Ticket History"
]) 

# Dashboard Overview
with overview_tab:
    st.subheader("Bussiness Overview")
    total_tickets = len(df)

    resolved_tickets = df[
        df["Resolution_Status"].str.lower() == "resolved"
    ].shape[0]

    open_tickets = total_tickets - resolved_tickets
    
    unique_customers = df["Customer_ID"].nunique()

    avg_contacts = df["Previous_Contacts"].mean()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Tickets", total_tickets)
    col2.metric("Resolved Tickets", resolved_tickets)
    col3.metric("Open/Other Tickets", open_tickets)
    col4.metric("Unique Customers", unique_customers)

    st.divider()

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Tickets by Channel")
        channel_data = (
            df["Channel"].value_counts().reset_index()
        )

        channel_data.columns = ["Channels", "Tickets"]

        import plotly.express as px

        fig = px.bar(
            channel_data,
            x = "Channels",
            y = "Tickets",
            text = "Tickets",
            title = "Customer Support Channels"
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader("Resolution Status")

        status_data = (
            df["Resolution_Status"].value_counts().reset_index()
        )
        status_data.columns = ["Status", "Tickets"]

        fig = px.pie(
            status_data,
            names = "Status",
            values = "Tickets",
            hole = 0.45,
            title = "Ticekt Resolution Distribution"
        )
        st.plotly_chart(fig, use_container_width=True)

        st.divider()

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Tickets by Product")
        product_data = (
            df["Product"].value_counts().reset_index()
        )
        product_data.columns = ["Product", "Tickets"]

        fig = px.bar(
            product_data,
            x = "Product",
            y = "Tickets",
            title = "Prosuct-wise Ticket Distribution."
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader("Customer Tier Distribution")
        tier_data = (
            df["Customer_tier"].value_counts().reset_index()
        )
        tier_data.columns = ["Customer Tier", "Tickets"]
        
        fig = px.pie(
            tier_data,
            names = "Customer Tier",
            values = "Tickets",
            hole = 0.45
        )
        st.plotly_chart(fig, use_container_width=True)

    st.divider()

    st.subheader("Ticket Trend Over Time")

    trend_df = df.copy()

    trend_df["Created_Date"] = pd.to_datetime(
        trend_df["Created_Date"],
        errors="coerce"
    )
    trend_data = (
        trend_df.dropna(subset=["Created_Date"])
        .groupby(
            trend_df["Created_Date"].dt.date
        )
        .size()
        .reset_index(name="Tickets")
    )

    trend_data.columns = ["Date", "Tickets"]

    fig = px.line(
        trend_data,
        x = "Date",
        y = "Tickets",
        markers = True,
        title = "Daily Customer Support Ticket Volume"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.caption(
        f"Average previous customer contacts: {avg_contacts: .2f}"
    )

# Ticket Explorer
with explorer_tab:
    st.subheader("Customer SUpport Ticket Explorer")
    ticket_ids = df["Ticket_ID"].astype(str).tolist()

    selected_ticket_id = st.selectbox(
        "Select a Ticket ID",
        ticket_ids,
        key = "explorer_ticket"
    )

    ticket = df[
        df["Ticket_ID"].astype(str) ==  selected_ticket_id
    ].iloc[0]

    col1,col2,col3 = st.columns(3)
    col1.metric("Customer ID", ticket["Customer_ID"])
    col2.metric("Channel", ticket["Channel"])
    col3.metric("Resolution Status", ticket["Resolution_Status"])

    st.divider()
    st.write("**Customer Ticket Message**")

    st.info(ticket["Ticket_Text"])

    col1, col2 = st.columns(2)
    with col1:
        st.write("**Products:**",ticket["Product"])
        st.write("**Customer Tier:**", ticket["Customer_tier"])

    with col2:
        st.write("**Created Date:**", ticket["Created_Date"])
        st.write("**Previous Contacts:**", ticket["Previous_Contacts"])

    with st.expander("View Complete Ticket Dataset"):
        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

# AI Assistant
with assistant_tab:
    st.subheader("AI-Powered Ticket Analysis")
    selected_ai_ticket = st.selectbox(
        "Choose a  ticket for AI Analysis",
        ticket_ids,
        key = "assistant_ticket"
    )
    ticket = df[
        df["Ticket_ID"].astype(str) == selected_ai_ticket
    ].iloc[0]

    st.write("**Customer Message:**")
    st.info(ticket["Ticket_Text"])

    analyze_button = st.button(
        "Analyze Ticket with AI",
        type= "primary"
    )
    if analyze_button:

        try:

            with st.spinner(
                "AI is analysing the ticket and generating recommendations..."
            ):

                analysis = analyze_ticket(ticket["Ticket_Text"])

                customer_response = generate_customer_response(
                    ticket["Ticket_Text"],
                    analysis
                )

                suggestions = generate_suggestions(
                    ticket["Ticket_Text"],
                    analysis
                )

                save_ticket_analysis(
                    ticket,
                    analysis,
                    customer_response,
                    suggestions,
                    st.session_state.source_file
                )

                st.session_state.last_ai_result = {
                    "ticket_id": selected_ai_ticket,
                    "analysis": analysis,
                    "customer_response": customer_response,
                    "suggestions": suggestions
                }

            st.success("Ticket successfully analysed and saved!")

        except Exception as e:

            st.error(f"AI analysis failed: {str(e)}")

    # DISPLAY AI RESULTS

    result = st.session_state.last_ai_result

    if result and result["ticket_id"] == selected_ai_ticket:

        analysis = result["analysis"]

        st.divider()

        st.subheader("AI Analysis Results")

        col1, col2, col3 = st.columns(3)

        col1.metric("Category", analysis["category"])

        col2.metric("Sentiment", analysis["sentiment"])

        col3.metric("Priority", analysis["priority"])

        st.write("**Ticket Summary**")

        st.info(analysis["summary"])

        st.write("**Key Issue**")

        st.write(analysis["key_issue"])

        st.divider()

        st.subheader("AI-Generated Customer Response")

        st.write(result["customer_response"])

        st.divider()

        st.subheader("Recommended Support Actions")

        st.write(result["suggestions"])


# Ticket History
with history_tab:

    st.subheader("Previously Analysed Tickets")

    history_df = get_ticket_history()

    if history_df.empty:

        st.info(
            "No analysed tickets found. "
            "Analyse a ticket using the AI Assistant first."
        )

    else:

        st.metric(
            "Total Analysed Tickets",
            len(history_df)
        )

        st.dataframe(
            history_df[
                [
                    "ticket_id",
                    "category",
                    "sentiment",
                    "priority",
                    "summary",
                    "analyzed_at"
                ]
            ],
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        st.subheader("Analyse History Details")

        history_ticket_id = st.selectbox(
            "Select an analysed ticket",
            history_df["ticket_id"].tolist(),
            key="history_ticket"
        )

        history_ticket = history_df[
            history_df["ticket_id"] == history_ticket_id
        ].iloc[0]

        st.write("**Original Customer Message**")

        st.info(history_ticket["ticket_text"])

        st.write("**AI Category:**", history_ticket["category"])

        st.write("**Sentiment:**", history_ticket["sentiment"])

        st.write("**Priority:**", history_ticket["priority"])

        st.write("**Summary:**", history_ticket["summary"])

        st.write("**Key Issue:**", history_ticket["key_issue"])

        st.divider()

        st.write("**Generated Customer Response**")

        st.write(history_ticket["customer_response"])

        st.write("**Suggested Actions**")

        st.write(history_ticket["suggestions"])

        csv_data = history_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "Download Analysis History",
            data=csv_data,
            file_name="customer_support_analysis_history.csv",
            mime="text/csv"
        )