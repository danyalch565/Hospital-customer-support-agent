import ollama

with open("hospital_data.txt", "r", encoding="utf-8") as file:
    hospital_info = file.read()

while True:
    question = input("Patient: ")

    prompt = f"""
You are a hospital customer support agent.

Hospital information:
{hospital_info}

Answer this question:
{question}
"""

    response = ollama.chat(
        model="llama3.1",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    print("Agent:", response["message"]["content"])