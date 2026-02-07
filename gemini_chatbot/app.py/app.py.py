import os
from dotenv import load_dotenv
import google.generativeai as genai
from memory import load_memory, add_message

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel(
    model_name="gemini-1.5-flash",
    tools=["google_search"]
)

print("🤖 Gemini Chatbot started. Type 'exit' to quit.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    history = add_message("user", user_input)

    response = model.generate_content(history)
    bot_reply = response.text

    print("Gemini:", bot_reply, "\n")

    add_message("model", bot_reply)
