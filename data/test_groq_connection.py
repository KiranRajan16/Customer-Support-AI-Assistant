from modules.llm_client import get_groq_client

client = get_groq_client()

print("Connecting to Groq API..")

try:
    response = client.chat.completions.create(
        model = "openai/gpt-oss-120b",
        messages=[
            {
                "role": "user",
                "content": "Introduce yourself in one sentence."
            }
        ],
        temperature=0.3,
        max_tokens=100
    )

    print("\nGroq API Connection successful!")
    print("AI response:")
    print(response.choices[0].message.content)

except Exception as e:
    print("\nGroq API connection failed!")
    print("Error:",e)