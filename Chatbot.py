# Simple Rule-Based Chatbot
import re

print("Chatbot: Hello! I'm your assistant. Type 'bye' to exit.")

while True:
    user_input = input("You: ").lower()

    if user_input == "bye":
        print("Chatbot: Goodbye! Have a nice day.")
        break

    # Pattern matching rules
    if re.search(r"hi|hello|hey", user_input):
        print("Chatbot: Hello! How can I help you today?")
    elif re.search(r"how are you", user_input):
        print("Chatbot: I'm doing great! Thanks for asking.")
    elif re.search(r"your name", user_input):
        print("Chatbot: I’m Chatbot, your virtual assistant.")
    elif re.search(r"time", user_input):
        from datetime import datetime
        now = datetime.now().strftime("%H:%M:%S")
        print(f"Chatbot: The current time is {now}")
    elif re.search(r"weather", user_input):
        print("Chatbot: I can't check live weather right now, but it's always sunny in Python!")
    else:
        print("Chatbot: I'm not sure about that. Can you rephrase?")
