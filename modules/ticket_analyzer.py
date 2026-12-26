import json
from modules.llm_client import get_groq_client

client = get_groq_client()

MODEL_NAME = "openai/gpt-oss-120b"

def analyze_ticket(ticket_text):
    prompt  = f"""
        You are an expert customer support ticket analyst.
        Analyze the following customer support ticket.
        Ticket: {ticket_text}
        Return the result strictly as JSON with these fields:

        {{
            "category": "One Category",
            "sentiment": "Positive, Neutral, or Negative",
            "priority": "Low, Medium, High, or Critical",
            "summary": "Short summary of the customer's issue",
            "key_issue": "Main problem reported by the customer"
        }}

        Choose category from:
        Product Complaint, Payment Issue, Refund Request,
        Delivery Delay, Account Access, Technical Support,
        Subscription Issue, General Inquiry.

        Do not include markdown fromatting.
        Return only valid json.
        """

    response = client.chat.completions.create(
        model= MODEL_NAME,
        messages= [
            {
                "role":"system",
                "content":"You are a customer support analyst. Always return valid JSON."
            },
            {
                "role":"user",
                "content": prompt
            }
        ],
        temperature=0.2,
        max_tokens=500
    )
    print("MODEL USED:", MODEL_NAME)
    print("RAW RESPONSE:", repr(response.choices[0].message.content))
    print("FINISH REASON:", response.choices[0].finish_reason)

    result = response.choices[0].message.content

    if not result or not result.strip():
        raise ValueError(
            "The AI returned an empty response."
            "Please try again or check the model response."
        )

    try:
        analysis = json.loads(result)
    
        required_fields = [
            "category",
            "sentiment",
            "priority",
            "summary",
            "key_issue"
        ]

        for field in required_fields:
            if field not in analysis:
                raise ValueError(f"Missing AI response field: {field}")

        allowed_categories = [
            "Product Complaint",
            "Payment Issue",
            "Refund request",
            "Delivery Delay",
            "Account Access",
            "Technical Support",
            "Subscription Issue",
            "General Inquiry"
        ]

        if analysis["category"] not in allowed_categories:
            raise ValueError("Invalid ticket category returned by AI.")

        if analysis["sentiment"] not in ["Positive", "Negative", "Neutral"]:
            raise ValueError("Invalid sentiment returned by AI.")

        if analysis["priority"] not in ["Low","Medium","High","Critical"]:
            raise ValueError("Invalid priority returned by AI.")

        return analysis
    
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON received from AI:{result}")from e
    

    