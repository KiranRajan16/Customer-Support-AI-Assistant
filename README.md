# AI-Powered Customer Support Ticket Intelligence & Response Assistant

## Project Overview

The **AI-Powered Customer Support Ticket Intelligence & Response Assistant** is a Generative AI application designed to streamline customer support operations by automatically analysing support tickets and generating actionable insights.

Built using Python, Streamlit, and the Groq API, the application analyses customer queries, identifies ticket categories, detects sentiment and priority, generates concise summaries, and creates context-aware customer responses and suggested actions.

The application also provides an interactive dashboard for exploring ticket data, monitoring support operations, and maintaining a history of AI-analysed tickets using SQLite.

## Key Features

- **Dataset Upload:** Supports CSV and Excel file uploads.
- **Ticket Classification:** Automatically identifies the category of customer support tickets.
- **Sentiment Analysis:** Identifies positive, negative, and neutral customer sentiment.
- **Priority Detection:** Classifies tickets based on their urgency.
- **AI-Powered Summarisation:** Generates concise ticket summaries and identifies key issues.
- **Customer Response Generation:** Creates context-aware responses to customer queries.
- **Action Recommendations:** Generates three suggested actions for resolving customer issues.
- **Interactive Dashboard:** Displays ticket statistics, trends, and visual analytics.
- **Ticket Explorer:** Allows users to explore individual customer support tickets.
- **AI Analytics:** Visualises AI-generated ticket categories, priorities, and sentiment.
- **Ticket History:** Stores analysed ticket information in an SQLite database.
- **Export Functionality:** Allows users to download ticket history as a CSV file.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| Groq API | Large Language Model integration |
| OpenAI GPT-OSS-120B | AI-powered ticket analysis and response generation |
| Pandas | Data processing and manipulation |
| Plotly | Interactive data visualisations |
| SQLite | Ticket analysis history storage |
| Python-dotenv | Environment variable management |
| Git & GitHub | Version control and project hosting |

## Project Structure

```text
Customer_Support_AI_Assistant/
│
├── app.py
├── requirements.txt
├── .env
├── .gitignore
├── README.md
│
├── data/
│   ├── customer_support_tickets.csv
│   ├── cleaned_customer_support_tickets.csv
│   ├── generate_dataset.py
│   ├── explore_dataset.py
│   └── ...
│
├── modules/
│   ├── __init__.py
│   ├── data_preprocessing.py
│   ├── data_validation.py
│   ├── llm_client.py
│   ├── ticket_analyzer.py
│   ├── ticket_processor.py
│   ├── response_generator.py
│   ├── suggestion_generator.py
│   └── database_manager.py
│
├── styles/
│   └── style.css
│
└── screenshots/
```

## Application Workflow

1. Upload a customer support ticket dataset in CSV or Excel format.
2. Validate and preprocess the uploaded data.
3. Select an individual customer support ticket.
4. Send the ticket information to the Groq-hosted language model.
5. Generate ticket classification, sentiment, priority, summary, and key issue.
6. Generate a customer response and three suggested actions.
7. Store the AI analysis and generated content in SQLite.
8. Explore historical analyses and interactive dashboard visualisations.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/KiranRajan16/Customer_Support_AI_Assistant.git
```

### 2. Navigate to the Project Directory

```bash
cd Customer_Support_AI_Assistant
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure the Groq API Key

Create a `.env` file in the project root directory.

```env
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your own Groq API key.

**Important:** Never upload your `.env` file or expose your API key publicly.

### 7. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## Dataset Information

The project uses a synthetic customer support ticket dataset containing 300 records.

The dataset includes information such as:

- Ticket ID
- Customer ID
- Created Date
- Communication Channel
- Product
- Customer Tier
- Previous Contacts
- Ticket Description
- Resolution Status

The dataset covers multiple customer support scenarios, including payment issues, product complaints, refund requests, delivery delays, account access, technical support, subscription issues, and general enquiries.

## Database

SQLite is used to maintain a persistent history of analysed tickets.

The database stores:
- Original ticket information
- AI-generated category, sentiment, and priority
- Ticket summary and key issue
- Generated customer response
- Suggested actions
- Source file and analysis timestamp

## Future Enhancements

- Multi-ticket batch AI analysis.
- Advanced support performance analytics.
- Integration with customer relationship management systems.
- Automated ticket routing based on priority and category.
- Deployment with secure API key management.

## Disclaimer

This project is developed for educational and portfolio purposes. The dataset contains synthetic customer support information and does not represent actual customer records.

AI-generated responses and recommendations should be reviewed before being used in real customer interactions.

## Author

**Kiran Rajan**

GitHub: https://github.com/KiranRajan16