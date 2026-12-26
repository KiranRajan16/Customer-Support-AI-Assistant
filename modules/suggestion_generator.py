from modules.llm_client import get_groq_client

client = get_groq_client()

MODEL_NAME = "openai/gpt-oss-120b"

def generate_suggestions(ticket_text, analysis):
    prompt = f"""
        You are a customer support operations specialist.
        Based on the following tickets, recommend practical 
        actions for the support team.

        Tickets:
        {ticket_text}

        Analysis:
        Category: {analysis['category']}
        Sentiment: {analysis['sentiment']}
        Priority: {analysis['priority']}
        Summary: {analysis['summary']}
        Key Issue: {analysis['key_issue']}

        Provide exactly 3 actionable recommendations.

        Keep the recommendations short and specific.
        Do not claim that any action has already been completed.
    """

    response = client.chat.completions.create(
        model= MODEL_NAME,
        messages = [
            {
                "role": "system",
                "content": "You are an experienced customer support representative."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature= 0.4,
        max_tokens= 600,
        reasoning_format= "hidden"
    )

    return response.choices[0].message.content.strip()
