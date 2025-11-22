"""
CodeAlpha Task 4 – Professional Rule-Based Chatbot
Developer: <Your Name>
Internship Domain: Python Development
"""

import datetime

def time_based_greeting():
    """Return greeting message based on current time"""
    hour = datetime.datetime.now().hour
    if 5 <= hour < 12:
        return "Good Morning ☀️"
    elif 12 <= hour < 18:
        return "Good Afternoon 🌞"
    else:
        return "Good Evening 🌙"


# Predefined responses dictionary
responses = {
    "hello": "Hello! How can I assist you today?",
    "hi": "Hi there! Nice to meet you.",
    "how are you": "I'm doing great! Thanks for asking. How about you?",
    "who are you": "I am a rule-based chatbot created using Python.",
    "what is your name": "My name is PyBot 🤖",
    "fine": "Glad to hear that! 😊",
    "good": "That's wonderful!",
    "thank you": "You're welcome! Happy to help.",
    "what are you doing": "I'm chatting with you 😊",
    "bye": "Goodbye! Have a great day 👋",
}


def chatbot_reply(user_input):
    """
    Returns chatbot reply based on keywords.
    If no match found → return default message
    """
    user_input = user_input.lower()

    # Check each keyword in dictionary
    for keyword in responses:
        if keyword in user_input:
            return responses[keyword]

    # Default fallback response
    return "I'm not sure I understand that. Could you rephrase?"


def start_chatbot():
    """Main conversation loop"""
    print("\n🤖 PYBOT CHATBOT – READY TO TALK")
    print(time_based_greeting())
    print("Type 'bye' anytime to exit\n")

    while True:
        user = input("You: ").strip()
        reply = chatbot_reply(user)
        print("Bot:", reply)

        if "bye" in user.lower():
            break


# Run Chatbot
if __name__ == "__main__":
    start_chatbot()
