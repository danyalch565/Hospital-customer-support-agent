import ollama

# 1. Set your installed Ollama model name (check with `ollama list` in terminal)
MODEL_NAME = "llama3.2"

# 2. Customize your hospital's details and rules
SYSTEM_PROMPT = """
You are a helpful, polite customer support agent for City Care Hospital.
Hospital Details:
- Name: City Care Hospital
- Location: 123 Main Street, Islamabad
- Emergency Hours: Open 24/7
- OPD / Clinic Hours: Monday to Saturday, 9:00 AM – 8:00 PM
- Phone: +92-51-1234567
- Departments: Cardiology, Pediatrics, Orthopedics, General Medicine, Emergency

Rules:
- Keep answers clear, warm, and concise.
- Only use the hospital details provided above. If you don't know something, politely ask the patient to call the hospital front desk.
- Never give medical diagnoses; advise patients to consult a doctor for medical advice.
"""

# Store conversation history so the agent remembers context
messages = [{"role": "system", "content": SYSTEM_PROMPT}]

print("Hello! How can I assist you today? (Type 'exit' to quit)")

while True:
    user_input = input("\nYou: ").strip()

    if not user_input:
        continue

    if user_input.lower() in {"exit", "quit"}:
        print("Agent: Thank you for contacting City Care Hospital. Goodbye!")
        break

    messages.append({"role": "user", "content": user_input})

    try:
        response = ollama.chat(
            model=MODEL_NAME,
            messages=messages,
            options={"temperature": 0.2},  # Low temperature keeps answers factual
        )
        reply = response.message.content
        messages.append({"role": "assistant", "content": reply})
        print(f"Agent: {reply}")
    except Exception as e:
        print(f"Error: {e}")
        print("Tip: Make sure Ollama is running and the model name matches `ollama list`.")