# chat.py (Serenity AI)

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv

# Load API
load_dotenv()

# Initialize model
model = ChatGoogleGenerativeAI(model="gemini-2.0-flash")

chat_history = [
    SystemMessage(content="You are Serenity AI, a calm, supportive, and mindful companion. "
                          "You provide empathetic and positive responses.")
]

while True:
    user_input = input("You: ")
    if user_input == "exit":
        break

    chat_history.append(HumanMessage(content=user_input))
    result = model.invoke(chat_history)
    chat_history.append(AIMessage(content=result.content))
    print("Serenity AI:", result.content)

print("Chat History:", chat_history)
