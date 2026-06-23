rules = {
    ("hello", "hi", "hey"): "Hey there! How can I help?",
    ("how are you", "how r u"): "I'm doing great, thanks!",
    ("your name", "who are you"): "I'm RuleBot, a rule-based chatbot.",
    ("what is ai", "artificial intelligence"): "AI is the simulation of human intelligence by machines.",
    ("joke",): "Why do programmers prefer dark mode? Because light attracts bugs!",
    ("help", "what can you do"): "I can greet you, tell jokes, answer basic questions, and say bye.",
    ("bye", "exit", "quit", "goodbye"): "EXIT",
}

print("RuleBot: Hello! Type 'bye' to exit.\n")

while True:
    user = input("You: ").lower().strip()
    response = "Sorry, I don't understand that."
    for keys, reply in rules.items():
        if any(k in user for k in keys):
            response = reply
            break
    if response == "EXIT":
        print("RuleBot: Goodbye!")
        break
    print(f"RuleBot: {response}\n")
