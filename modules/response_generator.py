from modules.llm_client import get_groq_client

client = get_groq_client()

MODEL_NAME = "openai/gpt-oss-120b"

def generate_customer_response(ticket_text, analysis):
    prompt = f"""
    You must respond directly to the customer's existing complaint.

    CUSTOMER'S ACTUAL MESSAGE:
    {ticket_text}

    ANALYSIS:
    Category: {analysis['category']}
    Priority: {analysis['priority']}
    Main Issue: {analysis['key_issue']}

    TASK:
    Write a personalised customer support response addressing
    the exact problem described above.

    STRICT RULES:
    - Do not ask the customer what their issue is.
    - Do not ask them to repeat information already provided.
    - Do not give a generic greeting-only response.
    - Mention the actual problem in your response.
    - Acknowledge their inconvenience.
    - Provide one practical next step.
    - Never invent completed actions or resolution timelines.
    - Do not include placeholders or template instructions.
    - Return only the final customer-facing response.

    EXAMPLE OF EXPECTED APPROACH:
    If the customer reports a delayed delivery and missing tracking
    updates, acknowledge the delivery delay and recommend checking
    the shipment status with the delivery team.

    Now write the response for the customer's actual message.
    """

    response = client.chat.completions.create(
        model = MODEL_NAME,
        messages = [
            {
                "role": "system",
                "content":"You are a professional customer support "
                    "representative. Produce natural, complete "
                    "customer-facing responses. Never output "
                    "template placeholders."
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
