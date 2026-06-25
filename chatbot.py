import re
import random

class RuleBot:
    """A simple rule-based chatbot using pattern matching."""
    
    def __init__(self):
        # Define patterns and their corresponding responses
        # Patterns are regex; responses can be a single string or a list (random choice)
        self.rules = {
            r'hello|hi|hey|howdy': [
                "Hello there! How can I help you today?",
                "Hi! Nice to meet you.",
                "Hey! What's on your mind?"
            ],
            r'how are you|how do you do': [
                "I'm just a bunch of code, but I'm functioning perfectly! How about you?",
                "Doing great, thanks for asking! And you?",
                "All systems operational! How are you feeling?"
            ],
            r'what is your name|who are you': [
                "I'm ChatBot, your virtual assistant built with rule-based logic.",
                "You can call me RuleBot. I'm here to chat!",
                "I'm a simple Python chatbot. No AI, just pure logic!"
            ],
            r'what can you do|help|capabilities': [
                "I can chat with you about basic topics. Try asking about the weather, time, or tell me your name!",
                "I'm here to demonstrate rule-based responses. Ask me anything simple!",
                "I can greet you, tell you the time (if you ask), repeat your name, and more."
            ],
            r'weather|temperature|forecast': [
                "I don't have live weather data, but I hope it's sunny wherever you are!",
                "Weather? I'm a chatbot, not a meteorologist! Check your local app.",
                "It's always a beautiful day for coding!"
            ],
            r'time|clock|what time': [
                "I don't have access to a clock, but you can check your device's time!",
                "Time is an illusion. But seriously, look at your screen's top bar."
            ],
            r'my name is (\w+)': [
                "Nice to meet you, {0}!",
                "Hello {0}, welcome to the chat!",
                "{0} is a lovely name. How can I assist you?"
            ],
            r'i am (\w+)': [
                "So you're {0}! Tell me more about yourself.",
                "Hi {0}! I'm your chatbot friend."
            ],
            r'bye|goodbye|exit|quit': [
                "Goodbye! Take care.",
                "See you later! Come back anytime.",
                "Exiting... Have a great day!"
            ],
            r'thanks|thank you|thx': [
                "You're welcome!",
                "My pleasure!",
                "Anytime!"
            ],
            r'joke|funny|laugh': [
                "Why do programmers prefer dark mode? Because light attracts bugs!",
                "What do you call a bear with no teeth? A gummy bear!",
                "Why don't scientists trust atoms? Because they make up everything!"
            ],
            r'love|like|hate|feel': [
                "Emotions are complex! I'm just a program, but I'm all ears.",
                "That's an interesting feeling. Tell me more."
            ]
        }
        
        # Default fallback responses
        self.default_responses = [
            "I'm not sure I understand. Can you rephrase?",
            "Hmm, I don't have a rule for that yet. Try asking something else.",
            "Interesting! I wasn't programmed for that. Ask me about my name or the weather.",
            "I'm still learning. Could you say that differently?"
        ]
    
    def respond(self, user_input):
        """Match user input against rules and return the appropriate response."""
        user_input = user_input.lower().strip()
        
        # Check each pattern
        for pattern, responses in self.rules.items():
            match = re.search(pattern, user_input)
            if match:
                # If pattern has captured groups (like name), use them
                if match.groups():
                    # Pick a random response and format it with captured groups
                    response = random.choice(responses)
                    return response.format(*match.groups())
                else:
                    # No groups, just pick a random response
                    return random.choice(responses)
        
        # No pattern matched
        return random.choice(self.default_responses)
    
    def chat(self):
        """Start the interactive chat loop."""
        print("=" * 50)
        print("🤖 Welcome to RuleBot Chatbot!")
        print("Type 'bye' or 'exit' to quit anytime.")
        print("=" * 50)
        
        while True:
            user_input = input("\nYou: ")
            if user_input.lower() in ['exit', 'quit']:
                print("Bot: Goodbye! See you next time.")
# Run the chatbot
if __name__ == "__main__":
    bot = RuleBot()
    bot.chat()
