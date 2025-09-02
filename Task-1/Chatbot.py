import re
import random

rules = {
    'hello|hi|hey': ['Hello!', 'Hi there!', 'Greetings!'],
    'how are you': ["I'm doing great, thank you!", "I'm a bot, but I'm operating perfectly."],
    'what is your name|your name': ["You can call me Chatbot.", "I'm a simple bot created to help you."],
    'how old are you': ["I don't have an age. I'm just code."],
    'what can you do': ["I can answer simple questions based on my rules.", "I can chat with you and provide predefined responses."],
    'bye|goodbye|see you': ['Goodbye!', 'Have a great day!', 'See you later!'],
    'thanks|thank you': ['You\'re welcome!', 'No problem!', 'My pleasure.']
}

def get_response(user_input):
    user_input = user_input.lower()
    
    for pattern, responses in rules.items():
        if re.search(pattern, user_input):
            return random.choice(responses)
            
    return "I'm sorry, I don't understand that. Can you please ask something else?"

def main():
    print("Bot: Hello! I am a simple chatbot. You can say 'bye' to exit.")
    while True:
        user_input = input("You: ")
        response = get_response(user_input)
        print("Bot:", response)
        
        if "goodbye" in response.lower() or "see you" in response.lower() or "bye" in response.lower():
            break

if __name__ == "__main__":
    main()
